"""Cross-lane checks against two explicitly checked-out Mission 10 candidates."""
import json
from pathlib import Path
import sys

def main(kg_path, ag_path):
    kg_path=Path(kg_path).resolve();ag_path=Path(ag_path).resolve()
    for stem in ("snapshot","query-spec","query-result"):
        name=f"knowledge-graph.{stem}.v0.1.schema.json"
        assert (kg_path/"contracts"/name).read_bytes()==(ag_path/"contracts"/name).read_bytes()
    assert (kg_path/"fixtures/graph-interop.json").read_bytes()==(ag_path/"fixtures/graph-interop.json").read_bytes()
    sys.path[:0]=[str(kg_path),str(ag_path)]
    import graph
    import agent
    s=graph.build(graph.pinned_sources()); assert len(s["nodes"])==96 and len(s["edges"])==188
    fixture=json.loads((kg_path/"fixtures/graph-interop.json").read_text())
    example=graph.build([(fixture["source_pin"],graph.canonical(fixture["source_manifest"]))])
    assert example==fixture["snapshot"]
    for entry in fixture["queries"]:assert graph.query(example,entry["spec"])==entry["result"]
    steps=[dict(step_id=f"step_{i:02}",tool_id="kg.query_prerequisites",tool_version="0.1.0",typed_arguments=x["arguments"],depends_on=[],approval_required=False) for i,x in enumerate(fixture["queries"],1)]
    plan=agent.seal(dict(contract_id="agents.plan.v0.1",schema_version="0.1.0",plan_id="plan.integration.synthetic",goal="Read three synthetic graph lookups",graph_snapshot_ref={k:example[k] for k in ("contract_id","snapshot_id","snapshot_sha256")},steps=steps,max_steps=3,deadline=dict(max_total_duration_ms=1000,not_after_utc="2026-12-18T12:00:00Z"),resource_bounds=dict(max_total_input_bytes=16384,max_total_output_bytes=262144,max_memory_mib=128,max_retries_per_step=0)))
    record=agent.run(plan);assert record["status"]=="COMPLETED"
    observed=[e["typed_outcome"]["producer_status"] for e in record["events"] if "producer_status" in e["typed_outcome"]]
    assert observed==["OK_EMPTY","OK","UNKNOWN_CONCEPT"]
    assert record["diagnostics"]["scientific_validation_level"]=="L0"
    assert record["diagnostics"]["license"]=="NOASSERTION"
    bad=agent.seal(dict(plan,graph_snapshot_ref=dict(plan["graph_snapshot_ref"],snapshot_sha256="0"*64)))
    rejected=agent.run(bad);assert rejected["status"]=="FAILED_INTEGRITY" and rejected["resource_usage"]["steps_executed"]==0
    print(json.dumps(dict(schema_bytes_equal=3,fixture_bytes_equal=True,graph_nodes=len(s["nodes"]),graph_edges=len(s["edges"]),snapshot_sha256=s["snapshot_sha256"],producer_statuses=observed,wrong_snapshot_rejected=True,validation_level="L0",license="NOASSERTION"),sort_keys=True))

if __name__=="__main__":
    main(*sys.argv[1:])
