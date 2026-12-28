# Verified multi-agent workflow


[Run the reproducible CPU-only handoff example](examples/verified_workflow.py). Three independent checks plus an explicit bridge distinguish logical correctness, byte integrity, and causal provenance.

| Synthetic scenario | Benchkit logic | Artifact bytes | Tracecheck structure | Cross-tool binding |
| --- | --- | --- | --- | --- |
| Clean | pass | pass | pass | pass |
| Wrong arithmetic, consistent hashes | reject | pass | pass | pass |
| Byte-only tampering (LF → CRLF) | pass | reject | pass | pass |
| Trace refers to old file bytes | pass | pass | pass | reject |
| Missing causal parent in final event | pass | pass | reject | pass |

From a checkout of this profile repository, use Python 3.10+ and Git. Clone the three public repositories and check out the exact commits below. Then run the example with paths to those clean checkouts:

```sh
git clone https://github.com/jackey668/agent-tracecheck.git
git -C agent-tracecheck checkout 90737eea776a152f3cddf7a77506dcd0d2c5c6e1
git clone https://github.com/jackey668/agent-benchkit.git
git -C agent-benchkit checkout fd17766d6d3507fcd79d7b96921d5e0bf539406e
git clone https://github.com/jackey668/agent-artifact.git
git -C agent-artifact checkout 4678cfc02f20bb1a3f4829a28003bc9c8ffc16c3
python examples/verified_workflow.py --tracecheck agent-tracecheck --benchkit agent-benchkit --artifact agent-artifact
```

The script calls each tool’s actual CLI, grades the receipt files, verifies all selected bytes and binds each trace artifact to its manifest entry. Only the clean scenario is accepted. The missing-parent case preserves the clean manifest identity and fails only Tracecheck with specific causality diagnostics. An exit of 0 means all five **expected outcomes** occurred; it does not mean every scenario passed. The fixtures are generated deterministically in a temporary directory, not a live agent run, and do not prove authentication, real model accuracy, or general scientific correctness.

