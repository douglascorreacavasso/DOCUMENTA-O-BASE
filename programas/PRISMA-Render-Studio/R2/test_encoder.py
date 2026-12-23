import copy,json
from encode_demo import validate_plan,encode,ROOT
plan=json.loads((ROOT/'synthetic-plan.json').read_text())
assert validate_plan(plan)['width']==1280
cases=[]
for k,v in [('format','EXR (sequência)'),('resolution','3840 × 2160'),('fps','60'),('engine','GPU'),('cache','C:/temp'),('quality','101'),('quality','NaN'),('command','echo')]:
 p=copy.deepcopy(plan);p['draft'][k]=v
 try:validate_plan(p)
 except ValueError:cases.append(k+'='+v)
 else:raise AssertionError(k)
for n in ['../run-escape','C:/run-output','run-../escape','run-A','']:
 try:encode(plan,n)
 except ValueError:cases.append('path:'+n)
 else:raise AssertionError(n)
try:encode(plan,'run-test-r2')
except FileExistsError:cases.append('no-overwrite')
else:raise AssertionError('overwrite')
print(json.dumps({'negative_cases':cases,'count':len(cases)},indent=2))
