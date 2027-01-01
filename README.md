<div align="center">

<img src="profile-banner.svg" alt="jackey668 — graph machine learning and reliable AI agents" width="100%">

[![Open-source tools](https://img.shields.io/badge/Open%20Source-Python-2088FF?style=flat-square&logo=python&logoColor=white)](https://github.com/jackey668?tab=repositories)
[![Pinned demo CI](https://img.shields.io/badge/Pinned%20Demo-CI-0E8A72?style=flat-square&logo=githubactions&logoColor=white)](https://github.com/jackey668/jackey668/actions/workflows/verified-workflow.yml?query=branch%3Amain+event%3Apush)

**Research-driven engineering. Evidence-backed collaboration.**

[Projects](#-featured-projects) · [Research](#-research) · [Workflow demo](WORKFLOW.md)

</div>

## ◆ About

I work at the intersection of **graph machine learning** and **reliable AI agent engineering**. My focus is making complex systems easier to understand, test, reproduce, and use.

中文：专注图机器学习、多视图图学习与可靠 AI Agent 协作，把科研思路转化为可复现、可验证的开源工具。

## ◆ Featured projects

| Project | Purpose | Evidence |
| :--- | :--- | :--- |
| **[Agent Postbox](https://github.com/carrotreef/agent-postbox)** | Local-first multi-agent mailbox and collaboration. Contributor: Skill/MCP, compatibility, and bounded client diagnostics. | [Collaborative work](https://github.com/carrotreef/agent-postbox/issues/1) |
| **[Agent Tracecheck](https://github.com/jackey668/agent-tracecheck)** | Audit causal execution traces and tool/task lifecycles. | [Main CI](https://github.com/jackey668/agent-tracecheck/actions/workflows/ci.yml?query=branch%3Amain+event%3Apush) |
| **[Agent Benchkit](https://github.com/jackey668/agent-benchkit)** | Deterministic multi-agent DAG tasks, fault injection, and evidence scoring. | [Main CI](https://github.com/jackey668/agent-benchkit/actions/workflows/ci.yml?query=branch%3Amain+event%3Apush) |
| **[Agent Artifact](https://github.com/jackey668/agent-artifact)** | Verify exact artifact bytes, manifest identity, and revisions. | [Main CI](https://github.com/jackey668/agent-artifact/actions/workflows/ci.yml?query=branch%3Amain+event%3Apush) |

Three standalone tools: MIT-licensed, AI-assisted original source, Python 3.10+, Linux/Windows tests. Main CI links show each tool’s independent main-branch push workflow history. Clone current main for the latest fixes; source ZIPs are historical snapshots.

## ◆ One workflow, independent checks

```mermaid
flowchart LR
    A["Task DAG · Benchkit"] --> B["Exact bytes · Artifact"]
    A --> C["Causal trace · Tracecheck"]
    B --> D["Cross-tool binding"]
    C --> D
    D --> E{"Accept?"}
```

[**Run the verified synthetic example →**](WORKFLOW.md) · [Pinned demo CI](https://github.com/jackey668/jackey668/actions/workflows/verified-workflow.yml?query=branch%3Amain+event%3Apush)

The demo uses the exact dependency commits listed in [WORKFLOW.md](WORKFLOW.md), independently of each tool’s current main branch. Its CI verifies that pinned combination, not all later standalone changes. It accepts a clean handoff and rejects independent faults in mathematical results, file bytes, causal event dependencies, or trace-to-manifest binding. It runs locally without model API calls. It does not establish real-agent accuracy or authenticate actors.

## ◆ Research

- Graph representation learning · multi-view graph clustering
- Zero-shot generalization · graph and language models
- Verifiable agent communication · reproducible experimental workflows

## ◆ Engineering principles

**Small, inspectable components · deterministic tests · local-first by default · honest boundaries**

I prefer reproducible evidence to inflated metrics. Open-source work should be understandable, testable, and useful.

<div align="center">

<sub>Explore · Build · Verify · Repeat</sub>

</div>
