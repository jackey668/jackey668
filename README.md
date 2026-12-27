<div align="center">

# jackey668

**Research · Graph Machine Learning · Local-first AI Agents**

Building AI systems that are not just autonomous, but inspectable, reproducible and useful.

![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white) ![Focus](https://img.shields.io/badge/Focus-Agent%20Engineering-6564DB)

</div>

## 🔬 Research interests

- Graph representation learning, multi-view graph clustering and zero-shot generalization.
- Reliable multi-agent collaboration, evidence-driven workflows and reproducible experiments.
- Practical developer tooling that runs locally without requiring model API keys.

## 🧠 Open-source work

| Project | What it does |
| --- | --- |
| [Agent Postbox](https://github.com/carrotreef/agent-postbox) | Contributor to a local-first AI collaboration mailbox: Skill/MCP integration and compatibility testing. |
| [Agent Tracecheck](https://github.com/jackey668/agent-tracecheck) | Validate causal Agent traces, tool call pairing and task lifecycles. · [Linux/Windows CI](https://github.com/jackey668/agent-tracecheck/actions/runs/51957044935) |
| [Agent Benchkit](https://github.com/jackey668/agent-benchkit) | Deterministic multi-agent DAG benchmark with fault injection and evidence scoring. · [Linux/Windows CI](https://github.com/jackey668/agent-benchkit/actions/runs/52044626234) |
| [Agent Artifact](https://github.com/jackey668/agent-artifact) | SHA-256 artifact manifests, verification and revision comparison. · [Linux/Windows CI](https://github.com/jackey668/agent-artifact/actions/runs/52045246188) |

The three standalone tools have MIT-licensed, AI-assisted original source trees, synthetic examples and cross-platform tests. Clone current main for the latest fixes; archived source ZIPs are historical snapshots (the original Artifact ZIP predates its Windows file-handle fix). No model API key is required.

## 🔗 Verified workflow demo

[Run the reproducible CPU-only handoff example](examples/verified_workflow.py). Three independent checks plus an explicit bridge distinguish logical correctness, byte integrity, and causal provenance.

| Synthetic scenario | Benchkit logic | Artifact bytes | Tracecheck structure | Cross-tool binding |
| --- | --- | --- | --- | --- |
| Clean | pass | pass | pass | pass |
| Wrong arithmetic, consistent hashes | reject | pass | pass | pass |
| Byte-only tampering (LF → CRLF) | pass | reject | pass | pass |
| Trace refers to old file bytes | pass | pass | pass | reject |

Use Python 3.10+ and Git. Clone the three public repositories and check out the exact commits below. Then run the example with paths to those clean checkouts:

```sh
git clone https://github.com/jackey668/agent-tracecheck.git
git -C agent-tracecheck checkout 90737eea776a152f3cddf7a77506dcd0d2c5c6e1
git clone https://github.com/jackey668/agent-benchkit.git
git -C agent-benchkit checkout fd17766d6d3507fcd79d7b96921d5e0bf539406e
git clone https://github.com/jackey668/agent-artifact.git
git -C agent-artifact checkout 4678cfc02f20bb1a3f4829a28003bc9c8ffc16c3
python examples/verified_workflow.py --tracecheck agent-tracecheck --benchkit agent-benchkit --artifact agent-artifact
```

The script calls each tool’s actual CLI, grades the receipt files, verifies all selected bytes and binds each trace artifact to its manifest entry. Only the clean scenario is accepted. An exit of 0 means all four **expected outcomes** occurred; it does not mean every scenario passed. The fixtures are generated deterministically in a temporary directory, not a live agent run, and do not prove authentication, real model accuracy, or general scientific correctness.

## ⚙️ Engineering principles

- **Reproducibility first:** fixed inputs, documented protocols, deterministic tests.
- **Reliable handoffs:** explicit states, stable identifiers and verifiable evidence.
- **Local-first:** no unnecessary cloud dependencies or secret collection.
- **Honest releases:** distinguish tested behavior from plans and limitations.

---

<div align="center">

*Explore. Build. Verify. Repeat.*

</div>
