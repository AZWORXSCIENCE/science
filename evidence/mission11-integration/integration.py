"""Compare transport results against the pinned producer; no public service."""
import importlib.util,json,sys
from pathlib import Path
from urllib.parse import urlencode
def load(name,path):
    spec=importlib.util.spec_from_file_location(name,path)
    m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);return m
def main(api_dir,mcp_dir,kg,agents):
    a=Path(api_dir);m=Path(mcp_dir)
    assert (a/"producer.py").read_bytes()==(m/"producer.py").read_bytes()
    assert (a/"fixtures/run-summary.json").read_bytes()==(m/"fixtures/run-summary.json").read_bytes()
    sys.path.insert(0,str(a.resolve()))
    from producer import Producer,SNAPSHOT,canonical
    api=load("mission11_api",a/"api.py");mcp=load("mission11_mcp",m/"mcp_server.py")
    p=Producer(kg,agents);server=mcp.Server(p)
    def call(method,**params):
        return server.handle(canonical({"jsonrpc":"2.0","id":1,"method":method,"params":dict(params,_meta={mcp.P+"protocolVersion":mcp.VERSION,mcp.P+"clientCapabilities":{}})}))
    root=p.snapshot["topological_order"][0]
    statuses=set()
    for op,cid,depth,limit in [("get_node",root,0,1),("prerequisites",root,4,32),("dependents",root,4,1),("learning_order",root,4,32),("get_node","math.unknown.concept",0,1)]:
        spec=dict(snapshot_sha256=SNAPSHOT,operation=op,concept_id=cid,max_depth=depth,max_results=limit)
        wire=api.request(p,"GET","/v0.1/graph/query?"+urlencode(spec))
        spec.update(contract_id="knowledge-graph.query-spec.v0.1",schema_version="0.1.0")
        result=call("tools/call",name="graph.query",arguments=spec)["result"]["structuredContent"]
        assert result==json.loads(wire[2])==p.graph.query(p.snapshot,spec)
        statuses.add(result["status"])
    assert statuses=={"OK","OK_EMPTY","OK_TRUNCATED","UNKNOWN_CONCEPT"}
    spec["snapshot_sha256"]="0"*64
    assert "error" in call("tools/call",name="graph.query",arguments=spec)
    http=api.request(p,"GET","/v0.1/graph/query?"+urlencode({k:v for k,v in spec.items() if k not in ("contract_id","schema_version")}))
    assert http[0]==409 and "contract_id" not in json.loads(http[2])
    for uri,record in server.resources.items():
        actual=json.loads(call("resources/read",uri=uri)["result"]["contents"][0]["text"])
        if uri==mcp.SNAP_URI:path="/v0.1/graph/snapshot"
        else:path="/v0.1/agents/run-records/"+uri.split("/")[-2]
        assert actual==record==json.loads(api.request(p,"GET",path)[2])
    assert "error" in call("resources/read",uri="file:///private")
    assert api.request(p,"GET","/v0.1/agents/run-records/unknown")[0]==404
    assert api.request(p,"POST","/v0.1/health")[0]==405
    assert "error" in call("tools/call",name="agent.run",arguments={})
    print(json.dumps({"cases":["X11-01","X11-02","X11-03","X11-04","X11-05"],"scope":"local subset; no independent SDK or host isolation certification","snapshot_sha256":SNAPSHOT,"statuses":sorted(statuses),"record_projections":len(p.records),"adapter_bytes_equal":True},sort_keys=True))
if __name__=="__main__":main(*sys.argv[1:])
