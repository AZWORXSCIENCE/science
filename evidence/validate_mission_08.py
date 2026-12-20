"""Check the central Mission 08 engineering closeout records; not scientific review."""
import graphlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

def load(path):
    return json.loads((ROOT / path).read_text(encoding="utf-8"))

def main():
    registry = load("registry/repositories.json")
    evidence = load("evidence/mission-08-closeout.json")
    inventory = load("proposals/mission-08-inventory.json")
    prior = load("evidence/mission-07-closeout.json")
    rows = evidence["domain_results"]
    assert len(registry) == 30 and len({r["name"] for r in registry}) == 30
    # Mission 08 counts are the historical baseline; only explicitly
    # authorized, evidence-backed Mission 10 and 11 lanes may change it.
    closeout10 = ROOT / "evidence/mission-10-closeout.json"
    added = {"knowledge-graph", "agents"} if closeout10.exists() else set()
    closeout11 = ROOT / "evidence/mission-11-closeout.json"
    added11 = {"api", "mcp"} if closeout11.exists() else set()
    assert sum(r["status"] == "reserved" for r in registry) == 11 - len(added | added11)
    assert sum(r["status"] == "draft-active" for r in registry) == 14 + len(added | added11)
    if added:
        newer = load("evidence/mission-10-closeout.json")
        assert {r["repository"] for r in newer["lanes"]} == added
        assert newer["total_acceptance_cases"] == 32 and newer["total_additional_tests"] == 3
        assert newer["validation_level"] == "L0" and newer["license"] == "NOASSERTION"
        for row in newer["lanes"]:
            entry = next(r for r in registry if r["name"] == row["repository"])
            assert entry["status"] == "draft-active"
            assert entry["engineering_checkpoint"]["revision"] == row["revision"]
            assert entry["engineering_checkpoint"]["post_merge_ci_run"] == row["post_merge_ci"]["id"]
            assert row["pr_ci"]["status"] == row["post_merge_ci"]["status"] == "success"
        assert {r["name"] for r in registry if r["status"] == "reserved"} == {
            "simulation", "datasets", "research", "validation", "benchmarks",
            "mcp", "api", "web", "visualization",
        } - added11
    if added11:
        assert added == {"knowledge-graph", "agents"}
        assert (ROOT / "decisions/0014-mission-11-draft-activation.md").is_file()
        newer11 = load("evidence/mission-11-closeout.json")
        assert {r["repository"] for r in newer11["lanes"]} == added11
        assert sum(r["acceptance_test_methods"] for r in newer11["lanes"]) == 32
        assert sum(r["additional_tests"] for r in newer11["lanes"]) == 5
        assert newer11["validation_level"] == "L0" and newer11["license"] == "NOASSERTION"
        assert len(newer11["cross_transport"]["cases"]) == 5
        assert all(x["conclusion"] == "success" for x in newer11["cross_transport"]["post_merge_ci"])
        for row in newer11["lanes"]:
            entry = next(r for r in registry if r["name"] == row["repository"])
            assert entry["status"] == "draft-active"
            assert entry["engineering_checkpoint"]["revision"] == row["revision"]
            assert entry["engineering_checkpoint"]["post_merge_ci_run"] == row["post_merge_ci"][0]["id"]
            assert row["local_tests_failed"] == 0
            assert row["pr_ci"] and row["post_merge_ci"]
            assert all(run["conclusion"] == "success" for run in row["pr_ci"] + row["post_merge_ci"])
    assert len(rows) == 8 and len({r["repository"] for r in rows}) == 8
    assert all(r["concept_count"] == 6 and r["original_files"] == 53 and r["failed"] == r["skipped"] == 0 for r in rows)
    assert sum(r["cases_passed"] for r in rows) == 586
    assert sum(r["source_registry_entries"] for r in rows) == 278
    assert sum(r["original_files"] for r in rows) == 424
    assert all(r["pre_merge_ci"]["status"] == r["post_merge_ci"]["status"] == "success" for r in rows)
    for row in rows:
        record = next(r for r in registry if r["name"] == row["repository"])
        assert record["status"] == "draft-active"
        assert record["research_preparation"]["material_integrated"] == 6
        assert record["engineering_checkpoint"]["revision"] == row["revision"]
        assert record["engineering_checkpoint"]["post_merge_ci_run"] == row["post_merge_ci"]["id"]
    full = evidence["dependency_graph"]["nodes"]
    graph = {n["id"]: set(n["prerequisites"]) for n in full}
    assert len(graph) == len(full) == 96
    assert sum(len(refs) for refs in graph.values()) == 188
    assert all(refs <= graph.keys() for refs in graph.values())
    assert len(tuple(graphlib.TopologicalSorter(graph).static_order())) == 96
    for n in prior["nodes"] + inventory["nodes"]:
        assert graph[n["id"]] == set(n["prerequisites"])
    assert len(prior["nodes"]) == len(inventory["nodes"]) == 48
    assert evidence["validation_level"] == "L0" and evidence["license"] == "NOASSERTION"
    assert evidence["human_scientific_review"] == evidence["rights_clearance"] == "pending"
    print("Mission 08 closeout: 8 domains, 586 cases recorded; 96 nodes, 188 edges, zero missing/cycles; registry consistent.")

if __name__ == "__main__":
    main()
