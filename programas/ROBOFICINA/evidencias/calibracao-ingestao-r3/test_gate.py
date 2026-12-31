import copy,unittest
from pathlib import Path
from gate import *
def fixture(schema,qty="pose_x",time_series=True):
    unit=schema["quantity_units"][qty][0]
    out=[]
    for i,split in enumerate(("calibration","validation")):
        group="fictional-"+qty+"-config-"+str(i)
        sid="synthetic:"+qty+":"+str(i)
        row=[{"session_id":sid,"trial_id":"synthetic-trial-"+str(i),"group_id":group,"split":split,"sample_index":j,
            "timestamp_s":j/5 if time_series else None,"quantity":qty,"measured":1+j/100,"reference":1+j/100,"unit":unit,"uncertainty":0.01,"uncertainty_basis":"invented positive fixture, not measured"} for j in range(2)]
        out.append({"schema":schema["schema"],"session_id":sid,"scope":"synthetic_fixture",
        "source":{"kind":"synthetic_fixture","uri":"fixture:fictional/no-real-data","version":"1","rights":"own_synthetic","artifact_sha256":digest(row),"retrieved_on":"2026-12-31"},
        "equipment_id":"invented-bench","part_batch":"synthetic-batch",
        "procedure":{"id":"fixture-procedure","revision":"1","method":"invented values only","sampling":"time_series" if time_series else "static","reference_coordinate_frame":"invented-frame","uncertainty_method":"invented uncertainty","measured_quantity":qty,"acquired_on":"2026-12-31"},
        "condition":{"environment_description":"synthetic","temperature_K":293.15,"surface_description":"synthetic","load_condition":"synthetic","configuration_family":group},
        "instrument":{"id":"imaginary-sensor","type":"fixture","calibration_sha256":digest({"fixture":"calibration"}),"calibration_scope":qty,"calibrated_on":"2026-12-01","valid_until":"2027-01-31","resolution":0.001,"resolution_unit":unit},
        "reference":{"id":"imaginary-independent-reference","independence":"declared_independent","method":"fixture only","provenance_sha256":digest({"fixture":"independent-reference"}),"uncertainty":0.002,"uncertainty_unit":unit,"coordinate_frame":"invented-frame"},
        "drift_policy":{"method":"pre_post_reference_residual","limit":0.02,"unit":unit,"pre_check":0.01,"post_check":0.015,"evidence_sha256":digest({"fixture":"pre_post"})},
        "split_policy":{"group_key":"configuration_family","frozen_before_evaluation":True,"assignment_sha256":digest({group:split})},"rows":row})
    return out
def selftest(schema,r2):
    checks=[]
    def ok(name,condition):
        assert condition,name;checks.append(name)
    def mutate(name,f,expected):
        x=fixture(schema);f(x);result=evaluate(x,schema);ok(name,result["state"]=="hold_quality" and any(expected in e for e in result["issues"]))
    x=fixture(schema);p=evaluate(x,schema);ok("positive fixture structural only",p["state"]=="structurally_reviewable_fixture" and not p["promotion"] and not p["physical_certification"])
    for qty in schema["quantity_units"]:
        z=evaluate(fixture(schema,qty,time_series=qty not in ("mass","geometry_length","geometry_angle","friction_coefficient","backlash_linear","backlash_angular")),schema)
        ok("unit:"+qty,z["state"]=="structurally_reviewable_fixture")
    mutate("missing unit",lambda x:x[0]["rows"][0].update(unit=None),"unit_or_quantity_missing")
    mutate("wrong unit",lambda x:x[0]["rows"][0].update(unit="mm"),"unit_or_quantity_missing")
    mutate("non-independent ref",lambda x:x[0]["reference"].update(independence="controller"),"reference_not_independent")
    mutate("same sensor ref",lambda x:x[0]["reference"].update(id=x[0]["instrument"]["id"]),"reference_not_independent")
    mutate("missing timestamp",lambda x:x[0]["rows"][0].update(timestamp_s=None),"timestamp_missing")
    mutate("duplicate timestamps",lambda x:x[0]["rows"][1].update(timestamp_s=0),"timestamps_not_strictly_increasing")
    mutate("drift excessive",lambda x:x[0]["drift_policy"].update(post_check=0.2),"drift_exceeds_predeclared_limit")
    mutate("missing drift",lambda x:x[0]["drift_policy"].update(post_check=None),"drift_missing_or_invalid")
    mutate("missing uncertainty",lambda x:x[0]["rows"][0].update(uncertainty=None),"measurement_reference_uncertainty_missing_or_invalid")
    mutate("zero uncertainty not missing",lambda x:x[0]["rows"][0].update(uncertainty=0),"measurement_reference_uncertainty_missing_or_invalid")
    mutate("missing calibration hash",lambda x:x[0]["instrument"].update(calibration_sha256=None),"evidence_hash_missing_or_invalid")
    mutate("calibration expired",lambda x:x[0]["instrument"].update(valid_until="2026-12-30"),"calibration_expired_or_future")
    mutate("frame mismatch",lambda x:x[0]["reference"].update(coordinate_frame="wrong"),"frame_unknown_or_mismatch")
    mutate("group not frozen",lambda x:x[0]["split_policy"].update(frozen_before_evaluation=False),"group_assignment_not_frozen")
    mutate("assignment tampered",lambda x:x[0]["split_policy"].update(assignment_sha256="0"*64),"assignment_hash_mismatch")
    mutate("bad source scope",lambda x:x[0]["source"].update(kind="local_measurement_declared"),"source_scope_mismatch")
    mutate("duplicate index",lambda x:x[0]["rows"][1].update(sample_index=0),"sample_index_missing_or_duplicate")
    mutate("missing reference",lambda x:x[0]["rows"][0].update(reference=None),"measurement_reference_uncertainty_missing_or_invalid")
    mutate("bool not numeric",lambda x:x[0]["rows"][0].update(measured=True),"measurement_reference_uncertainty_missing_or_invalid")
    def leak(x):
        g=x[0]["condition"]["configuration_family"];x[1]["condition"]["configuration_family"]=g
        for r in x[1]["rows"]:r["group_id"]=g
        x[1]["split_policy"]["assignment_sha256"]=digest({g:"validation"})
    mutate("configuration leakage",leak,"configuration_in_both")
    mutate("wrong calibration scope",lambda x:x[0]["instrument"].update(calibration_scope="wrong"),"calibration_scope_mismatch")
    mutate("fixture content mutation",lambda x:x[0]["rows"][0].update(measured=99),"fixture_rows_hash_mismatch")
    mutate("malformed scope",lambda x:x[0].update(scope=[]),"malformed_contract")
    f=io.StringIO();w=csv.DictWriter(f,fieldnames=schema["row_columns"],lineterminator="\n");w.writeheader();w.writerows(r for s in fixture(schema) for r in s["rows"]);csv_text=f.getvalue()
    ok("CSV projection exact",verify_csv_projection(csv_text,fixture(schema),schema))
    ok("CSV altered measurement rejected",not verify_csv_projection(csv_text.replace(",1.0,1.0,",",9.0,1.0,",1),fixture(schema),schema))
    ok("CSV changed header rejected",not verify_csv_projection(csv_text.replace("timestamp_s","timestamp_unknown",1),fixture(schema),schema))
    actual=assess_published_r2(r2)
    ok("copper real gaps",{"unit_missing","timestamps_missing","reference_not_independent","sensor_calibration_evidence_missing","drift_evidence_missing"}<=set(actual["copper"]))
    ok("slosh actual scope and metadata",{"independent_reference_not_proven","not_robot_pose","sensor_calibration_evidence_missing","drift_evidence_missing"}<=set(actual["slosh"]) and "units_and_timestamps_documented" in actual["passes"]["slosh"])
    ok("actual R2 never promoted",actual["state"]=="documentary_only" and not actual["promotion"])
    return {"schema":"roboficina.calibration-qa/1","passed":len(checks),"checks":checks,"fixture_positive":p,"r2_actual_gaps":actual,"hardware":False,"runtime_changed":False,"promoted":False}

if __name__=="__main__":
    root=Path(__file__).resolve().parent
    schema=json.loads((root/"schema.json").read_text(encoding="utf-8"))
    raw=(root.parent/"fisica-dados-reais-r2.json").read_bytes()
    assert hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\0"+raw).hexdigest()=="c9f2e3ec928e7d87fac834649ad77267c2fb2c89","R2 blob pin mismatch"
    r2=json.loads(raw)
    assert verify_csv_projection((root/"fixture-medicoes.csv").read_text(encoding="utf-8"),json.loads((root/"fixture-sessoes.json").read_text(encoding="utf-8")),schema)
    out=selftest(schema,r2)
    print(json.dumps(out,ensure_ascii=False,indent=2))
