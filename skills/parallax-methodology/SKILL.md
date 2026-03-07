---
name: parallax-methodology
description: "Multi-agent deep investigation methodology for complex systems. Use when you need true understanding through multiple perspectives, progressive depth, and execution-based verification."
---

# Parallax Discovery Methodology

## Overview

Parallax Discovery is a multi-agent, multi-pass investigation methodology for achieving true understanding of complex systems. Named after astronomical parallax — determining a star's true position by observing from multiple angles — the methodology uses independent agent perspectives, progressive waves of increasing rigor, and execution-based evidence to build understanding that no single investigator could achieve alone.

**Use when:** You need true understanding of a complex system, not a quick answer. The system has interacting mechanisms, cross-cutting concerns, or documentation that may be incomplete or misleading.

**Don't use when:** You need a quick factual answer, the question is narrow and well-defined, or the cost of being wrong is low.

## The Three-Wave Funnel

Investigation proceeds through waves that narrow scope and increase rigor. The funnel shape is deliberate — broad discovery first, then targeted verification, then adversarial stress testing. Each wave builds on the previous, informed by discrepancies and unknowns identified earlier.

**Wave 1 — Discovery:** Cast a wide net. Dispatch triplicate agent teams (3 agents per topic), each with fresh context (`context_depth="none"`) so no agent inherits another's biases. Each agent writes to its own isolated directory — no conflicts, no accidental harmonization. Agents produce findings, evidence, DOT diagrams, and unknowns. DOT diagrams are discovery tools, not just documentation — the act of forcing findings into a visual representation reveals missing connections, circular dependencies, and components mentioned in prose but not actually connected to anything. The lead investigator then reads all artifacts, identifies cross-cutting insights and discrepancies, and produces a reconciliation document. Critically, the lead investigator does NOT reconcile by fiat — discrepancies are marked for investigation, never resolved by picking the "more plausible" answer.

**Wave 2 — Verification:** Focused deep dives on specific discrepancies and unknowns from Wave 1. Dispatch one to two expert agents per discrepancy, chosen for expertise matching the discrepancy type — code-level discrepancies get code-tracing agents with LSP skills (goToDefinition, findReferences, hover); behavioral questions get research-oriented agents. Triplicates are typically not needed here because verification is targeted, not exploratory. Every resolution MUST include an `evidence.md` with file:line citations. "I read the code and it looks like X" is not evidence — "file.py:42 shows X because [specific logic]" is evidence. Claims without code-level evidence are marked as "unresolved" and may feed Wave 3. Each discrepancy gets a clear verdict: RESOLVED, PARTIALLY RESOLVED, or UNRESOLVED.

**Wave 3 — Adversarial:** Execution-based stress testing of the strongest claims. Antagonist agents receive NO prior findings — they investigate from scratch. Their sole purpose is to disprove claims. Framing matters: "Find cases where X is NOT true" produces better results than "Verify X is true." Antagonist agents write actual test scripts, run actual code, and capture actual output as proof. Execution output is the primary evidence — not code reading, not documentation. Results are categorized: CONFIRMED (claim survived), REFUTED (claim disproved), PARTIALLY REFUTED (claim needs qualification), or CORRECTED (directionally right but quantitatively wrong). In our foundational investigation, 18 agents across two waves read the same `deep_merge` function and identified its list-replacement behavior. None could determine whether it actually breaks anything in practice. A single antagonist agent running actual tests proved two live collision sites in production bundle compositions. Code reading identifies mechanisms; execution proves impact.

**Synthesis:** Reconcile all wave findings into a coherent context transfer package. Read ALL artifacts from all waves and identify the final state of every claim — confirmed, refuted, corrected, or still unknown. Produce deliverables: a unified understanding document organized by topic with confidence levels, a consolidated architecture diagram, prioritized open questions, and methodology notes capturing what worked and what didn't. The synthesis output should serve as a context transfer package — any future session can load it and have the investigation's full understanding without re-running the investigation.

**Approval gates** between waves allow course correction. The lead investigator's reconciliation provides the information; the user's approval message provides the direction. Steering options include adding topics, redirecting focus, requesting triplicates for specific discrepancies, or skipping to synthesis when confidence is sufficient. Course correction happens between waves, never during — mid-wave corrections contaminate the triplicate pattern by injecting bias into agents that should be investigating independently.

## The Triplicate Pattern

Every discovery topic gets three independent agents, each with a distinct role that determines what it looks for and how it looks. The three roles are complementary, not redundant — they attack the same topic from different angles to produce genuine depth.

- **Code Tracer (HOW):** Answers "How does this actually work in the code?" Traces actual code execution paths using LSP operations (goToDefinition, findReferences, hover) for precise navigation. Cites exact file paths and line numbers for every claim. Follows the implementation through function calls, conditionals, and error paths. Produces findings.md, evidence.md, diagram.dot, unknowns.md.

- **Behavior Observer (WHAT):** Answers "What does this actually look like in practice?" Examines many real instances (10+ artifacts minimum), catalogs structure, quantifies patterns, and counts instances. Looks at what exists in the codebase, not what the documentation says should exist. Produces findings.md, catalog.md, patterns.md, diagram.dot, unknowns.md.

- **Integration Mapper (WHERE/WHY):** Answers "Where do things connect, and why does that matter?" Maps how mechanisms integrate across boundaries. For every mechanism, asks: "How does this compose with every other mechanism?" Looks at the spaces between mechanisms, not just within them. Produces integration-map.md, diagram.dot, unknowns.md.

**Evidence from our investigation:** Every triplicate team had unique discoveries per agent. Gamma-3 found two confirmed bugs (deep_merge list replacement, @ prefix resolution failure). Delta-3 articulated the governing architectural principle ("config flows, state doesn't"). Epsilon-2 discovered anti-rationalization tables — a novel prompt engineering technique. Gamma-2 busted an assumption by proving thin bundle prevalence is 58%, not universal. The Integration Mapper (agent 3) consistently found the most architecturally significant insights because it looks at cross-mechanism boundaries rather than internals — the spaces between things reveal what analysis of the things themselves misses.

Fresh context (`context_depth="none"`) for every agent is non-negotiable. If agents share context, you get three variations of the same narrative, not three independent perspectives. Each agent must form its own understanding from primary sources. Discrepancies between agents then reflect genuine differences in perspective, not information cascading from a shared starting point. The entire value of the triplicate pattern depends on genuine independence.

## The Artifact Strategy

**Directory isolation:** Every investigator agent writes to its own isolated subdirectory within the investigation workspace. No conflicts, no accidental harmonization. When the lead investigator reads artifacts, each agent's complete analysis is self-contained. The directory boundary makes it impossible for agents to accidentally harmonize their findings.

**Directory structure:**

```
.investigation/
├── wave-1/
│   ├── {team-name}/
│   │   ├── agent-1-code-tracer/
│   │   │   ├── findings.md, evidence.md, diagram.dot, unknowns.md
│   │   ├── agent-2-behavior-observer/
│   │   │   ├── findings.md, catalog.md, patterns.md, diagram.dot, unknowns.md
│   │   └── agent-3-integration-mapper/
│   │       ├── integration-map.md, diagram.dot, unknowns.md
│   └── foreman-notes/reconciliation.md
├── wave-2/{discrepancy-id}/findings.md, evidence.md
├── wave-3/{challenge-id}/findings.md, test-scripts/, execution-output/
└── final/ (synthesis deliverables)
```

**File types by purpose:**
- `findings.md` — main narrative analysis; what the lead investigator reads first
- `unknowns.md` — what couldn't be determined and why; directly feeds the next wave's investigation agenda
- `evidence.md` — file:line citations for every claim; required in Wave 2, strongly encouraged in Wave 1
- `diagram.dot` — GraphViz visualization as a discovery tool; forcing findings into a diagram reveals gaps the prose glossed over
- `catalog.md` — structured inventory of instances examined (Behavior Observer); enables quantitative claims
- `patterns.md` — cross-cutting patterns and anti-patterns observed (Behavior Observer)
- `integration-map.md` — cross-boundary analysis (Integration Mapper)

**The notes protocol:** Every tier keeps its own isolated notes. Investigators write findings to their assigned directories. The lead investigator writes reconciliation to `foreman-notes/`. Nobody edits anyone else's files — reconciliation is synthesis, not editing. This isolation ensures every agent's original perspective is preserved intact, discrepancies remain visible, and any future reader can trace exactly which agent produced which finding.

**Many files > one big file.** Split by type for on-demand loading, appropriate viewers (DOT files render as graphs), targeted updates, and token management. A reader can grab just the evidence file without loading the full narrative, or just the unknowns to plan the next wave.

**Pull down source locally.** You cannot deeply investigate what you do not have local access to. Clone or submodule all target repositories into the investigation workspace before starting. Agents with local source can use LSP for precise navigation and cite exact file:line evidence. Agents without local source produce documentation-level findings at best.

## The Evidence Hierarchy

From strongest to weakest, with examples:

1. **Execution evidence** (highest) — Ran actual code, observed actual behavior, captured actual output. Example: "We ran 15 test scenarios against deep_merge and proved it silently drops list-type configuration at two live collision sites in production bundle compositions." This is the gold standard. Claims backed by execution evidence are confirmed.

2. **Code tracing** (high) — Traced the implementation with file:line citations, followed the logic through function calls and conditionals. Example: "hooks.rs:160 shows priority-ordered dispatch — hooks execute in priority order, not registration order." Claims backed by code tracing are provisional — they identify mechanisms correctly but may miss runtime behavior.

3. **Documentation** (medium) — Read docs, README files, comments, inline documentation. Example: "The README says hooks support Python and Rust." Documentation can be outdated, incomplete, or aspirational. In our investigation, the Python HookRegistry turned out to be dead code despite being documented.

4. **Assumption** (low — must flag) — Inferred from patterns, analogies, or prior experience. Example: "It probably works like other plugin systems." Assumptions must be explicitly flagged as such and never presented as findings. They feed future investigation, not conclusions.

Claims backed only by code reading are provisional. The adversarial wave exists specifically to promote claims from code-tracing level to execution level — or refute them. In our foundational investigation, 18 agents of code reading correctly identified the deep_merge list-replacement mechanism, but none could determine whether it actually breaks anything in practice. One execution-based test settled the question definitively.

## Key Principles

- **Discrepancies are VALUABLE, not failures.** When two agents disagree, the disagreement reveals where understanding is shallow. Reconciling by fiat — picking the "more plausible" answer — destroys the signal. Instead, every discrepancy gets tracked with an ID (D-01, D-02, etc.) and investigated independently in the verification wave. Status progression: IDENTIFIED → UNDER INVESTIGATION → RESOLVED or UNRESOLVED. In our foundational investigation, the most important architectural insights came from investigating why agents disagreed, not from what any single agent concluded.

- **Execution > reading.** Code reading identifies mechanisms; execution proves impact. Always push important claims to execution-level evidence. In our investigation, one execution-based test proved two live collision sites and a 50% underestimate in token budget calculations that 18 agents of code reading across two waves could not determine.

- **Fresh context for genuine independence.** Every agent in a triplicate must be dispatched with `context_depth="none"`. No agent inherits another's biases or preliminary conclusions. If agents share context, you get three variations of the same narrative. The entire value of multi-perspective investigation depends on the perspectives being genuinely independent.

- **Course-correct between waves, not during.** Mid-wave corrections contaminate the triplicate pattern by injecting bias into agents that should be investigating independently. Use approval gates between waves for steering. The lead investigator's reconciliation provides information; the user's approval message provides direction. Exception: if an agent is clearly stuck (wrong repo, broken tools), cancel and re-dispatch — that's error recovery, not course correction.

## Deep Reference

For detailed guidance on each aspect of the methodology:

- @parallax-discovery:context/methodology.md — core methodology, governing principles, evidence hierarchy, when to use
- @parallax-discovery:context/triplicate-pattern.md — why 3 agents, the three roles, agent selection guidance
- @parallax-discovery:context/artifact-strategy.md — directory structure, file types, notes protocol, naming conventions
- @parallax-discovery:context/wave-protocol.md — detailed protocol for each wave type, between-wave reconciliation, re-run protocol
