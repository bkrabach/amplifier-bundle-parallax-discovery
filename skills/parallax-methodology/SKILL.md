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

Investigation proceeds through waves that narrow scope and increase rigor:

**Wave 1 — Discovery:** Broad exploration with triplicate agent teams (3 agents per topic). Each agent investigates independently with fresh context. Produces findings, evidence, diagrams, and unknowns. The lead investigator reconciles, identifies discrepancies.

**Wave 2 — Verification:** Focused deep dives on specific discrepancies from Wave 1. One to two expert agents per discrepancy. Code-level evidence (file:line citations) required for every claim. Resolves disagreements definitively.

**Wave 3 — Adversarial:** Execution-based stress testing of the strongest claims. Antagonist agents write test scripts, run actual code, and capture output as proof. Promotes claims to highest confidence or refutes them.

**Synthesis:** Reconcile all wave findings into a coherent context transfer package — unified understanding, architecture diagrams, open questions, and methodology notes.

Approval gates between waves allow course correction. The lead investigator's reconciliation informs; the user's approval message steers.

## The Triplicate Pattern

Every discovery topic gets three independent agents, each with a different role:

- **Code Tracer (HOW):** Traces actual code execution paths. Uses LSP, cites file:line. Produces findings.md, evidence.md, diagram.dot, unknowns.md.
- **Behavior Observer (WHAT):** Observes patterns from 10+ real artifacts. Catalogs structure, quantifies. Produces findings.md, catalog.md, patterns.md, diagram.dot, unknowns.md.
- **Integration Mapper (WHERE/WHY):** Maps cross-mechanism boundaries. Finds what the others miss. Produces integration-map.md, diagram.dot, unknowns.md.

Fresh context (`context_depth="none"`) for every agent is non-negotiable — shared context produces three variations of the same narrative, not three independent perspectives.

## The Artifact Strategy

**Directory isolation:** Every agent writes to its own subdirectory. No conflicts, no accidental harmonization.

**File types by purpose:**
- `findings.md` — main narrative analysis
- `unknowns.md` — what couldn't be determined (feeds next wave)
- `evidence.md` — file:line citations for every claim
- `diagram.dot` — GraphViz visualization (discovery tool, not just documentation)
- `catalog.md` — structured inventory (Behavior Observer)
- `patterns.md` — cross-cutting patterns (Behavior Observer)
- `integration-map.md` — cross-boundary analysis (Integration Mapper)

**Many files > one big file.** Split by type for on-demand loading, appropriate viewers, and token management.

## The Evidence Hierarchy

From strongest to weakest:

1. **Execution evidence** — ran code, observed behavior, captured output
2. **Code tracing** — traced implementation with file:line citations
3. **Documentation** — read docs, README files, comments
4. **Assumption** — inferred from patterns or prior experience

Claims backed only by code reading are provisional. The adversarial wave exists to promote claims to execution-level evidence or refute them.

## The Notes Protocol

Every tier keeps its own isolated notes:

- **Investigators** write findings to their assigned directories
- **The lead investigator** writes reconciliation to `foreman-notes/`
- **Nobody edits anyone else's files** — reconciliation is synthesis, not editing

## Key Principles

- **Discrepancies are valuable.** When agents disagree, the disagreement reveals where understanding is shallow. Never reconcile by fiat — investigate the discrepancy.
- **Execution > reading.** Code reading identifies mechanisms; execution proves impact. In our foundational investigation, 18 agents of code reading missed a bug that one execution-based test found.
- **Pull down the source locally.** You can't investigate what you don't have. Clone target repos before starting.
- **DOT diagrams are discovery tools.** Forcing findings into a diagram reveals missing connections and contradictions.
- **Course-correct between waves, not during.** Mid-wave corrections contaminate the triplicate pattern. Use approval gates between waves for steering.

## Deep Reference

For detailed guidance on each aspect of the methodology:

- @parallax-discovery:context/methodology.md — core methodology, governing principles, evidence hierarchy, when to use
- @parallax-discovery:context/triplicate-pattern.md — why 3 agents, the three roles, agent selection guidance
- @parallax-discovery:context/artifact-strategy.md — directory structure, file types, notes protocol, naming conventions
- @parallax-discovery:context/wave-protocol.md — detailed protocol for each wave type, between-wave reconciliation, re-run protocol
