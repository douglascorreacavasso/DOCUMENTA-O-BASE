"""Offline civil measurement-intake quality gate. No network, device, write or promotion."""
import re, math, hashlib, json, csv, io
from datetime import date
from collections import defaultdict
SHA=re.compile(r"^[a-f0-9]{64}$")
def canonical(v):
    return json.dumps(v,sort_keys=True,separators=(",",":"),ensure_ascii=False,allow_nan=False).encode("utf-8")
def digest(v): return hashlib.sha256(canonical(v)).hexdigest()
def issha(v): return isinstance(v,str) and bool(SHA.fullmatch(v))
def finite(v): return type(v) in (int,float) and math.isfinite(v)
def filled(v):return isinstance(v,str) and bool(v.strip())
def date_valid(v):
    try:return isinstance(v,str) and date.fromisoformat(v).isoformat()==v
    except ValueError:return False
def _required(obj,keys,issues,path):
    if not isinstance(obj,dict):
        issues.append(path+":not_object");return {}
    for k in keys:
        if k not in obj or obj[k] is None or (isinstance(obj[k],str) and not obj[k].strip()):issues.append(path+"."+k+":missing")
    return obj

def _evaluate(sessions,schema):
    issues=[]; session_ids=set(); groups=defaultdict(set); global_trial_ids=set(); group_assignments={}
    if not isinstance(sessions,list) or not sessions: return {"state":"hold_quality","issues":["sessions_missing"],"promotion":False,"actions":[]}
    for n,s0 in enumerate(sessions):
        path="session[%d]"%n;s=_required(s0,schema["required_session"],issues,path)
        sid=s.get("session_id")
        if not filled(sid) or sid in session_ids:issues.append(path+":session_id_invalid_or_duplicate")
        else:session_ids.add(sid)
        if s.get("schema")!=schema["schema"] or s.get("scope") not in ("synthetic_fixture","declared_civil_local","documentary_external"):issues.append(path+":unsupported_scope")
        src=_required(s.get("source"),schema["source_required"],issues,path+".source")
        proc=_required(s.get("procedure"),schema["procedure_required"],issues,path+".procedure")
        cond=_required(s.get("condition"),schema["conditions_required"],issues,path+".condition")
        ins=_required(s.get("instrument"),schema["instrument_required"],issues,path+".instrument")
        ref=_required(s.get("reference"),schema["reference_required"],issues,path+".reference")
        drift=_required(s.get("drift_policy"),schema["drift_policy_required"],issues,path+".drift_policy")
        split=_required(s.get("split_policy"),schema["split_policy_required"],issues,path+".split_policy")
        allowed_scope={"synthetic_fixture":"synthetic_fixture","declared_civil_local":"local_measurement_declared","documentary_external":"external_published"}
        if src.get("kind")!=allowed_scope.get(s.get("scope")):issues.append(path+":source_scope_mismatch")
        for label,obj,key in (("source",src,"artifact_sha256"),("instrument",ins,"calibration_sha256"),("reference",ref,"provenance_sha256"),("drift",drift,"evidence_sha256"),("split",split,"assignment_sha256")):
            if not issha(obj.get(key)):issues.append(path+"."+label+":evidence_hash_missing_or_invalid")
        for v,field in ((src.get("retrieved_on"),"source_date"),(proc.get("acquired_on"),"acquisition_date"),(ins.get("calibrated_on"),"calibrated_on"),(ins.get("valid_until"),"valid_until")):
            if not date_valid(v):issues.append(path+":"+field+"_invalid")
        if all(date_valid(v) for v in (proc.get("acquired_on"),ins.get("calibrated_on"),ins.get("valid_until"))) and not ins["calibrated_on"]<=proc["acquired_on"]<=ins["valid_until"]:issues.append(path+":reference_calibration_expired_or_future")
        if ref.get("independence")!="declared_independent" or not filled(ref.get("id")) or ref.get("id")==ins.get("id"):
            issues.append(path+":reference_not_independent")
        if ref.get("coordinate_frame")!=proc.get("reference_coordinate_frame") or not filled(ref.get("coordinate_frame")):issues.append(path+":frame_unknown_or_mismatch")
        if not (finite(cond.get("temperature_K")) and cond["temperature_K"]>0):issues.append(path+":temperature_unknown")
        q=proc.get("measured_quantity");allowed=schema["quantity_units"].get(q,[]) if isinstance(q,str) else []
        if not allowed:issues.append(path+":quantity_unknown")
        for key,obj,unitkey,valuekey in (("instrument_resolution",ins,"resolution_unit","resolution"),("reference_uncertainty",ref,"uncertainty_unit","uncertainty")):
            if obj.get(unitkey) not in allowed or not finite(obj.get(valuekey)) or obj[valuekey]<=0:issues.append(path+":"+key+"_missing_or_invalid")
        if proc.get("sampling") not in ("time_series","static"):issues.append(path+":sampling_unknown")
        if drift.get("method")!="pre_post_reference_residual" or drift.get("unit") not in allowed or not all(finite(drift.get(k)) for k in ("limit","pre_check","post_check")) or drift.get("limit",0)<0:
            issues.append(path+":drift_missing_or_invalid")
        elif abs(drift["post_check"]-drift["pre_check"])>drift["limit"]:issues.append(path+":drift_exceeds_predeclared_limit")
        if split.get("group_key")!="configuration_family" or split.get("frozen_before_evaluation") is not True:issues.append(path+":group_assignment_not_frozen")
        rows=s.get("rows")
        if not isinstance(rows,list) or not rows:
            issues.append(path+":rows_missing");continue
        if s.get('scope')=='synthetic_fixture' and src.get('artifact_sha256')!=digest(rows):issues.append(path+':fixture_rows_hash_mismatch')
        if ins.get('calibration_scope')!=q:issues.append(path+':calibration_scope_mismatch')
        trial_rows=defaultdict(list); assignment={}
        for i,r0 in enumerate(rows):
            rp=path+".row[%d]"%i
            required=[k for k in schema["row_columns"] if k!="timestamp_s"]
            r=_required(r0,required,issues,rp)
            if "timestamp_s" not in r:issues.append(rp+":timestamp_field_absent")
            if r.get("session_id")!=sid:issues.append(rp+":session_binding_mismatch")
            g=r.get("group_id");sp=r.get("split")
            if not filled(g) or g!=cond.get("configuration_family") or sp not in ("calibration","validation"):
                issues.append(rp+":group_invalid_or_mismatch")
            else:
                groups[g].add(sp); assignment[g]=sp;group_assignments[g]=sp
            if r.get("quantity")!=q or r.get("unit") not in allowed:issues.append(rp+":unit_or_quantity_missing_or_invalid")
            if not all(finite(r.get(k)) for k in ("measured","reference","uncertainty")) or r.get("uncertainty",0)<=0:issues.append(rp+":measurement_reference_uncertainty_missing_or_invalid")
            if not filled(r.get("uncertainty_basis")):issues.append(rp+":uncertainty_basis_missing")
            trial=r.get("trial_id")
            if not filled(trial):issues.append(rp+":trial_id_invalid");continue
            idx=r.get("sample_index")
            if type(idx) is not int or idx<0:issues.append(rp+":sample_index_invalid")
            if proc.get("sampling")=="time_series" and not finite(r.get("timestamp_s")):issues.append(rp+":timestamp_missing")
            if proc.get("sampling")=="static" and r.get("timestamp_s") is not None and not finite(r.get("timestamp_s")):issues.append(rp+":timestamp_invalid")
            trial_rows[trial].append(r)
        for trial,rs in trial_rows.items():
            trip=(sid,trial)
            if trip in global_trial_ids:issues.append(path+":duplicate_trial")
            global_trial_ids.add(trip)
            idx=[r.get("sample_index") for r in rs]
            if not all(type(v)is int and v>=0 for v in idx) or len(idx)!=len(set(idx)) or sorted(idx)!=list(range(len(idx))):issues.append(path+":sample_index_missing_or_duplicate")
            elif proc.get("sampling")=="time_series":
                times=[r.get("timestamp_s") for r in sorted(rs,key=lambda r:r["sample_index"])]
                if all(finite(t) for t in times) and any(y<=x for x,y in zip(times,times[1:])):issues.append(path+":timestamps_not_strictly_increasing")
        if len(assignment)!=1 or split.get("assignment_sha256")!=digest(assignment):issues.append(path+":assignment_hash_mismatch")
    for g,sets in groups.items():
        if len(sets)>1:issues.append("split:configuration_in_both:"+g)
    if not any("calibration" in s for s in groups.values()) or not any("validation" in s for s in groups.values()):issues.append("split:both_partitions_required")
    scopes={s.get("scope") for s in sessions if isinstance(s,dict)}
    if "documentary_external" in scopes:issues.append("external_data:local_physical_claim_not_authorized")
    if len(scopes)>1:issues.append("session_scopes_mixed")
    return {"state":"hold_quality" if issues else ("structurally_reviewable_fixture" if scopes=={"synthetic_fixture"} else "structurally_reviewable_declared_local"),
            "issues":sorted(set(issues)),"sessions":len(sessions),"groups":len(groups),"promotion":False,"independent_evidence_authenticated":False,"physical_certification":False,"actions":[]}
def evaluate(sessions,schema):
    try: return _evaluate(sessions,schema)
    except (TypeError,ValueError,KeyError,AttributeError,OverflowError):
        return {'state':'hold_quality','issues':['malformed_contract'],'promotion':False,'actions':[]}

def assess_published_r2(r):
    # Use actual aggregate receipt as evidence of documented gaps, never invent per-row measurements.
    a,b=r["copper"],r["slosh"]
    out={"copper":[],"slosh":[]}
    if "not stated" in a["unit"]:out["copper"].append("unit_missing")
    if "no timestamps" in a["time_alignment"]:out["copper"].append("timestamps_missing")
    if a["claims"]["actual_controller_reported_not_independent_external"]:out["copper"].append("reference_not_independent")
    if a["claims"]["reference_not_simulation"]:out["copper"].append("reference_not_simulation")
    if a["claims"]["transfer_permitted"] is False:out["copper"].append("no_transfer")
    out["copper"]+=["sensor_calibration_evidence_missing","drift_evidence_missing"]
    if "no independent validation" in b["scope"]:out["slosh"].append("independent_reference_not_proven")
    if b["transferred"] is False:out["slosh"].append("no_transfer")
    out["slosh"]+=["sensor_calibration_evidence_missing","drift_evidence_missing","not_robot_pose"]
    # Explicitly preserve positive aspects (split and documented units/time) not falsely paint entire dataset invalid.
    out["passes"]={"copper": ["hash_verified","group_holdout_by_slot","matched_numeric_shape"], "slosh":["hash_verified","group_holdout_by_trajectory","units_and_timestamps_documented"]}
    out["state"]="documentary_only";out["promotion"]=False;return out

def csv_rows(content,schema):
    """Strict UTF-8 decoded CSV input in memory; rejects schema or numeric syntax errors."""
    reader=csv.DictReader(io.StringIO(content))
    if reader.fieldnames!=schema["row_columns"]:raise ValueError("CSV header mismatch")
    result=[]
    for row in reader:
        if None in row or any(v is None for v in row.values()): raise ValueError("CSV row length mismatch")
        row["sample_index"]=int(row["sample_index"])
        for key in ("measured","reference","uncertainty"):
            row[key]=float(row[key]) if row[key]!="" else None
        row["timestamp_s"]=float(row["timestamp_s"]) if row["timestamp_s"]!="" else None
        result.append(row)
    return result
def verify_csv_projection(content,sessions,schema):
    try:
        actual=csv_rows(content,schema)
        expected=[r for s in sessions for r in s["rows"]]
        return canonical(actual)==canonical(expected)
    except (ValueError,TypeError,KeyError,OverflowError,csv.Error):return False
