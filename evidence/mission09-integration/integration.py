"""Offline, synthetic interoperability smoke test; no scientific experiment or data release."""
import hashlib,json,os,subprocess,sys
from pathlib import Path
from jsonschema import Draft202012Validator

ROOT=Path(__file__).resolve().parent
PINS=json.loads((ROOT/'integration-pins.json').read_text())
def sha(raw):return hashlib.sha256(raw).hexdigest()
def canonical(x):return json.dumps(x,sort_keys=True,separators=(',',':'),allow_nan=False).encode()
def check(cond,msg):
    if not cond:raise ValueError(msg)

def integration(root,anchors):
    root=Path(root).resolve(); anchors=Path(anchors).resolve()
    # Pinned source inputs are verified by exact raw bytes; CI additionally checks Git revision.
    for repo,pin in PINS.items():
        for name,digest in pin['files'].items():
            check(sha((root/repo/name).read_bytes())==digest,'pin mismatch: '+repo+'/'+name)
    def lane(repo,code,stdin=None):
        result=subprocess.run([sys.executable,'-B','-c',code],cwd=root/repo,input=stdin,
          stdout=subprocess.PIPE,stderr=subprocess.PIPE,env={**os.environ,'AZWORX_ANCHORS':str(anchors)},timeout=20,check=True)
        return json.loads(result.stdout)
    # Each producer executes in its own interpreter; no cross-repository Python imports.
    sim=lane('simulation',"""from mission09 import *
from test_support import anchor,CASES
s=CASES[0]['input']; sym=s['model']['symbol']
r=run(s,{sym:anchor('engineering','system-modeling')[sym]})
assert r['status']=='ok',r
print(canonical(r).decode())""")
    ds=lane('datasets',"""from mission09 import *
from test_support import CASES
m=next(c['input']['manifest'] for c in CASES if c['id']=='DS_AC18')
assert check_manifest(m)['status']=='PASS_STRUCTURE_ONLY'
print(canonical(m).decode())""")
    val=lane('validation',"""from mission09 import *
from pathlib import Path
r=strict_load(Path('schema_examples.json').read_bytes())['validation.result-record.v0.1']
validate_record(r)
print(canonical(r).decode())""")
    raw_val=canonical(val)
    bench=lane('benchmarks',"""from mission09 import *
from test_support import CASES
import sys
raw=sys.stdin.buffer.read(); ref=validation_reference(raw,digest(raw))
assert correctness_gate(ref['status'],'PASSED')['execution_status']=='FAILED_CORRECTNESS_GATE'
s=sign_case(CASES[0]['input']); validate_case(s)
r={'contract_id':'benchmarks.result-record.v0.1','benchmark_id':s['benchmark_id'],'case_spec_sha256':s['case_spec_sha256'],'implementation_revision':s['implementation_revision'],'known_limitations':['Synthetic interoperability smoke test only.'],'result_id':'integration-not-run','case_spec_version':'0.1.0','execution_status':'NOT_RUN','comparability_eligible':False,'correctness_gate_result':{'status':'NOT_RUN','checks_evaluated':[],'failure_reason':None},'input_configuration':{'workload_id':s['workload']['workload_id'],'equivalence_key':s['workload']['equivalence_key']},'deterministic_metrics':[],'warnings':[],'validation_result_ref':ref,'reproducibility_metadata':{'validation_level':'L0','license_status':'NOASSERTION','acm_claim_scope':'not_executed','ai_assisted_generation':True,'human_reviewer':None}}
validate_result(r)
print(canonical(r).decode())""",raw_val)
    records={'simulation':sim,'datasets':ds,'validation':val,'benchmarks':bench}
    identifiers={'simulation':'run_id','datasets':'dataset_id','validation':'execution_id','benchmarks':'result_id','research':'record_id'}
    refs={}
    for repo,r in records.items():
        refs[repo]={'repository':repo,'revision':PINS[repo]['revision'],'contract_id':r['contract_id'],'artifact_id':r[identifiers[repo]],'sha256':sha(canonical(r))}
    # Bind typed identity, exact bytes and producer revision, never execute a path from a reference.
    def resolve(ref, raw, expected):
        check(ref==expected,'reference mismatch')
        check(sha(raw)==ref['sha256'],'artifact SHA mismatch')
        r=json.loads(raw)
        repo=ref['repository']
        check(r['contract_id']==ref['contract_id'] and r[identifiers[repo]]==ref['artifact_id'],'typed identity mismatch')
        schema=json.loads((root/repo/'contracts'/(r['contract_id']+'.schema.json')).read_bytes())
        Draft202012Validator(schema).validate(r)
        return r
    for repo,ref in refs.items():resolve(ref,canonical(records[repo]),ref)
    check(bench['validation_result_ref']['sha256']==refs['validation']['sha256'],'benchmark-to-validation digest mismatch')
    check(bench['validation_result_ref']['result_id']==refs['validation']['artifact_id'],'benchmark-to-validation ID mismatch')
    check(bench['validation_result_ref']['status']==val['status']=='NOT_RUN','status mismatch')
    research=lane('research',"""from mission09 import *
from test_support import CASES
import sys,json
refs=json.load(sys.stdin)
r=next(c['input'] for c in CASES if c['id']=='AC-RES-008')
r['scientific_limitations'].append('Synthetic cross-lane attachment test only; linked artifacts are not scientific evidence of this experiment.')
r['cross_lane_refs']={k+'_result_refs':[refs[k]] for k in ('simulation','validation')}
r['cross_lane_refs']['benchmark_result_refs']=[refs['benchmarks']]
r['cross_lane_refs']['dataset_manifest_refs']=[refs['datasets']]
assert not validate(r),validate(r)
print(canonical(r).decode())""",canonical(refs))
    for key,repo in [('simulation_result_refs','simulation'),('validation_result_refs','validation'),('benchmark_result_refs','benchmarks'),('dataset_manifest_refs','datasets')]:
        resolve(research['cross_lane_refs'][key][0],canonical(records[repo]),refs[repo])
    check(research['execution_status']=='NOT_RUN' and research['observed_results'] is None,'fabricated research evidence')
    for repo,ref in refs.items():
        for wrong,raw in [(dict(ref,revision='0'*40),canonical(records[repo])),(dict(ref,artifact_id='wrong'),canonical(records[repo])),(ref,canonical(records[repo])+b' ')]:
            try:resolve(wrong,raw,ref)
            except ValueError:pass
            else:raise AssertionError('invalid link accepted')
    return {'status':'PASS','positive_resolutions':8,'negative_rejections':12,'benchmark_not_run_gate':'PASS','research_not_run_preserved':True,'scope':'synthetic interoperability; no scientific claims'}
if __name__=='__main__':
    print(json.dumps(integration(sys.argv[1],sys.argv[2]),indent=2))
