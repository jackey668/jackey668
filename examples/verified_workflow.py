"""Run an offline, synthetic cross-tool verification demo from three local checkouts.

No model calls or arbitrary trace execution. The only subprocesses are the
explicit, pinned tools supplied by the operator. Each file is generated in
a fresh temporary directory. Do not point this demo at sensitive data.
"""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
import subprocess
import sys
import tempfile

TOOLS = {
    "tracecheck": ("agent_tracecheck", "90737eea776a152f3cddf7a77506dcd0d2c5c6e1"),
    "benchkit": ("agent_benchkit", "fd17766d6d3507fcd79d7b96921d5e0bf539406e"),
    "artifact": ("agent_artifact", "4678cfc02f20bb1a3f4829a28003bc9c8ffc16c3"),
}
SCENARIOS = {
    "clean": (True, True, True, True),
    "wrong_result": (False, True, True, True),
    "tampered_bytes": (True, False, True, True),
    "stale_trace": (True, True, True, False),
    "missing_causal_parent": (True, True, False, True),
}
CHECKS = ("semantic", "bytes", "causality", "binding")
CLEAN_MANIFEST_ID = "a309a33cae17bf6eb85b05544ae37b5b986c0979e229224092b8431ba3c74a2d"


def encoded(value):
    return json.dumps(value, sort_keys=True, separators=(",", ":"), ensure_ascii=False).encode("utf-8")


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def cli(roots, tool, *args, json_output=True):
    module, _ = TOOLS[tool]
    completed = subprocess.run([sys.executable, "-m", module, *(str(a) for a in args)],
                               cwd=roots[tool], capture_output=True, timeout=20, check=False)
    if completed.returncode not in (0, 1):
        raise RuntimeError(f"{tool} rejected invocation: exit {completed.returncode}")
    if json_output:
        return completed.returncode, json.loads(completed.stdout)
    return completed.returncode, completed.stdout


def trace_for(case, hashes):
    events = []
    def emit(kind, task, parents, data):
        event_id = f"e{len(events) + 1}"
        events.append({"id": event_id, "type": kind, "task": task,
                       "parents": parents, "data": data})
        return event_id
    start = emit("run.start", None, [], {"version": 1, "run_id": "synthetic-handoff"})
    last = {}
    for task in case["tasks"]:
        tid, deps = task["id"], task["dependencies"]
        created = emit("task.create", tid, [start] if not deps else [last[d] for d in deps],
                       {"depends_on": deps})
        running = emit("task.start", tid, [created, *(last[d] for d in deps)], {})
        call = emit("tool.call", tid, [running], {"tool": "synthetic.calculate"})
        result = emit("tool.result", tid, [call], {"call_id": call, "status": "ok"})
        published = emit("artifact.publish", tid, [result], {"artifact_id": tid,
                         "sha256": hashes[tid], "sources": [result]})
        last[tid] = emit("task.finish", tid, [published], {"status": "succeeded"})
    emit("run.finish", None, list(last.values()), {"status": "succeeded"})
    return b"".join(encoded(e) + b"\n" for e in events)


def run_scenario(roots, scenario, base):
    case_path = roots["benchkit"] / "examples" / "synthetic_research.json"
    case = json.loads(case_path.read_bytes())
    rc, fixture = cli(roots, "benchkit", "fixture", case_path, json_output=False)
    if rc:
        raise RuntimeError("fixture failed")
    rows = [json.loads(line) for line in fixture.splitlines()]
    if scenario == "wrong_result":
        row = rows[-1]
        row["value"] += 1
        row["artifact_sha256"] = sha(encoded({k: row[k] for k in ("task_id", "inputs", "value")}))
    root = base / scenario
    root.mkdir()
    names = {row["task_id"]: f'{row["task_id"]}.json' for row in rows}
    hashes = {}
    for row in rows:
        raw = encoded(row) + b"\n"
        tid = row["task_id"]
        (root / names[tid]).write_bytes(raw)
        hashes[tid] = sha(raw)
    # A new byte serialization can encode the same logical receipt.
    # This simulates a trace still pointing to the previous exact file bytes.
    if scenario == "stale_trace":
        last = root / names[rows[-1]["task_id"]]
        last.write_bytes(last.read_bytes() + b"\n")
    code, manifest = cli(roots, "artifact", "create", "--root", root, "--label",
                         "synthetic-workflow", *names.values())
    if code:
        raise RuntimeError("manifest creation failed")
    manifest_path = root / "manifest.json"
    manifest_path.write_bytes(encoded(manifest) + b"\n")
    if scenario == "tampered_bytes":
        last = root / names[rows[-1]["task_id"]]
        # Change bytes but not logical receipt; semantic grade still passes.
        last.write_bytes(last.read_bytes().replace(b"\n", b"\r\n"))
    code, verified = cli(roots, "artifact", "verify", "--root", root, manifest_path)
    bytes_ok = code == 0 and verified["verified"]
    # Grade the actual receipt files consumed, not a second in-memory fixture.
    receipts = [json.loads((root / names[row["task_id"]]).read_bytes()) for row in rows]
    trace_path = root / "bench.ndjson"
    trace_path.write_bytes(b"".join(encoded(row) + b"\n" for row in receipts))
    code, grade = cli(roots, "benchkit", "grade", case_path, trace_path)
    semantic_ok = code == 0 and grade["passed"]
    execution = root / "execution.ndjson"
    trace = trace_for(case, hashes)
    if scenario == "missing_causal_parent":
        raw_events = trace.splitlines()
        final = json.loads(raw_events[-1])
        assert final["type"] == "run.finish" and len(final["parents"]) > 1
        final["parents"].pop()
        raw_events[-1] = encoded(final)
        trace = b"\n".join(raw_events) + b"\n"
    execution.write_bytes(trace)
    code, causal = cli(roots, "tracecheck", "check", execution, "--json")
    causal_ok = code == 0 and causal["valid"]
    # Byte equality is a separate gate from logical receipt correctness.
    # Bind one manifest path per task to the trace's task and declared hash.
    entries = {item["path"]: item["sha256"] for item in manifest["files"]}
    published = {item["id"]: (item["task"], item["sha256"]) for item in causal["artifacts"]}
    binding_ok = (len(entries) == len(names) == len(published)
                  and set(entries) == set(names.values()) and set(published) == set(names)
                  and all(published[tid] == (tid, entries[name]) for tid, name in names.items()))
    checks = dict(zip(CHECKS, (semantic_ok, bytes_ok, causal_ok, binding_ok)))
    return {"checks": checks, "accepted": all(checks.values()), "manifest_id": manifest["manifest_id"],
            "semantic_issues": [issue["code"] for issue in grade["issues"]],
            "causal_diagnostics": [issue["code"] for issue in causal["diagnostics"]]}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for tool in TOOLS:
        parser.add_argument(f"--{tool}", type=Path, required=True, help="trusted local checkout")
    args = parser.parse_args()
    roots = {tool: getattr(args, tool).resolve() for tool in TOOLS}
    for tool, path in roots.items():
        proc = subprocess.run(["git", "-C", str(path), "rev-parse", "HEAD"],
                              capture_output=True, text=True, timeout=10, check=True)
        if proc.stdout.strip() != TOOLS[tool][1]:
            raise SystemExit(f"{tool}: unexpected revision; use documented commit")
        status = subprocess.run(["git", "-C", str(path), "status", "--porcelain"],
                                capture_output=True, text=True, timeout=10, check=True)
        if status.stdout:
            raise SystemExit(f"{tool}: checkout must be clean")
    with tempfile.TemporaryDirectory(prefix="synthetic-agent-workflow-") as temp:
        results = {name: run_scenario(roots, name, Path(temp)) for name in SCENARIOS}
    expected = all(tuple(results[name]["checks"][key] for key in CHECKS) == checks
                   for name, checks in SCENARIOS.items())
    expected = expected and results["clean"]["manifest_id"] == CLEAN_MANIFEST_ID
    expected = expected and results["missing_causal_parent"]["manifest_id"] == CLEAN_MANIFEST_ID
    expected = expected and results["missing_causal_parent"]["causal_diagnostics"] == [
        "run.causal", "run.missing_finish"]
    expected = expected and all(not results[name]["causal_diagnostics"] for name in SCENARIOS
                                if name != "missing_causal_parent")
    print(json.dumps({"expected_outcomes": expected, "scenarios": results}, indent=2, sort_keys=True))
    return 0 if expected else 1


if __name__ == "__main__":
    raise SystemExit(main())
