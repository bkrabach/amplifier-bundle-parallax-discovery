# Parallax Discovery Methodology

## What Is Parallax Discovery?

Parallax Discovery is a multi-agent, multi-pass deep investigation methodology for achieving true understanding of complex systems. The name comes from astronomical parallax — determining the true position of a star by observing it from multiple positions in Earth's orbit. A single observation gives you a point; multiple observations from different angles give you depth.

The same principle applies to understanding complex software systems. A single agent reading code produces a plausible narrative. Three agents investigating independently — each from a different angle — produce depth. They find what the others miss, contradict each other where understanding is shallow, and converge where understanding is solid.

## Why It Exists

Understanding complex systems is hard. Documentation lies, assumptions compound, and single-perspective analysis misses cross-cutting concerns. Traditional approaches — reading docs, tracing code, asking experts — each produce partial pictures that can be confidently wrong.

Parallax Discovery exists because:

- **Single-perspective analysis misses things.** In our foundational investigation, every triplicate team had at least one agent that found something the others missed — including two confirmed bugs and the governing architectural principle of the target system.
- **Code reading identifies mechanisms; execution proves impact.** 18 agents across two waves read the same `deep_merge` function and identified its list-replacement behavior. Only execution-based testing in Wave 3 proved it actually breaks real bundle compositions at two live collision sites.
- **Discrepancies are information, not failures.** When two agents disagree, the disagreement itself reveals where understanding is shallow. Reconciling by fiat (picking the "more plausible" answer) destroys the signal. Investigating the discrepancy produces the deepest insights.

## Three Governing Principles

### 1. Multi-Perspective

Every investigation topic gets at least three independent agents, each with a different role and angle of attack. Fresh context (`context_depth="none"`) ensures genuine independence — no agent inherits another's biases or assumptions.

### 2. Progressive Depth

Investigation proceeds in waves, each building on the previous:

- **Wave 1 — Discovery:** Broad exploration with triplicate agent teams. Cast a wide net.
- **Wave 2 — Verification:** Focused deep dives on specific discrepancies and unknowns from Wave 1. Code-level evidence required.
- **Wave 3 — Adversarial:** Execution-based challenges against the strongest claims. Write tests, run code, prove or disprove.
- **Synthesis:** Reconcile all findings into a coherent deliverable set.

Each wave narrows scope and increases rigor. The funnel shape is deliberate — broad discovery first, then targeted verification, then adversarial stress testing.

### 3. Execution-Based Evidence

The evidence hierarchy, from strongest to weakest:

1. **Execution evidence** — ran actual code, observed actual behavior, captured actual output
2. **Code tracing** — traced the implementation with file:line citations, followed the logic
3. **Documentation** — read docs, README files, comments
4. **Assumption** — inferred from patterns, analogies, or prior experience

Claims backed only by code reading are provisional. Claims backed by execution evidence are confirmed. The adversarial wave exists specifically to promote claims from level 2 to level 1 (or refute them).

## When to Use Parallax Discovery

**Use it when:**

- You need true understanding of a complex system, not a quick answer
- The system has multiple interacting mechanisms or cross-cutting concerns
- Existing documentation may be incomplete, outdated, or misleading
- You're making architectural decisions that depend on understanding how things actually work
- Previous investigation attempts produced confident but wrong conclusions
- You need a transferable knowledge package that others can build on

**Don't use it when:**

- You need a quick factual answer (use direct code search or documentation)
- The question is narrow and well-defined (use a single focused agent)
- The system is simple enough that one agent can fully understand it
- You're under time pressure and need "good enough" over "deeply correct"
- The cost of being wrong is low

Parallax Discovery is expensive — it dispatches many agents across multiple waves. Use it when the cost of misunderstanding exceeds the cost of thorough investigation.

## The Three-Wave Funnel

```
Wave 1: Discovery (broad, triplicate teams)
  │  3 agents × N topics → independent findings
  │  Artifacts: findings, evidence, unknowns, diagrams
  ▼
Lead Investigator Reconciliation
  │  Cross-cutting insights, discrepancy list
  ▼
Approval Gate → User reviews, redirects
  ▼
Wave 2: Verification (focused, per-discrepancy)
  │  1-2 expert agents per discrepancy
  │  file:line evidence required for every claim
  ▼
Lead Investigator Reconciliation
  ▼
Approval Gate → User reviews
  ▼
Wave 3: Adversarial (execution-based challenges)
  │  Antagonist agents challenge strongest claims
  │  Write tests, run code, capture output
  ▼
Synthesis
  │  Reconcile all waves into final deliverables
  ▼
Context Transfer Package
```

Each wave builds on the previous, informed by discrepancies and unknowns identified earlier. Approval gates between waves allow course correction — adding topics, redirecting focus, or skipping waves when confidence is sufficient.

## Evidence From Our Investigation

Parallax Discovery was developed and proven through a real investigation of the Amplifier ecosystem:

- **Scale:** 18 agent investigations across 3 waves, producing 80+ artifact files and 10+ DOT diagrams
- **Discovery:** Every triplicate team had unique findings per agent. Gamma-3 found two confirmed bugs (deep_merge list replacement, @ prefix resolution failure). Delta-3 articulated the governing architectural principle ("config flows, state doesn't"). Epsilon-2 discovered anti-rationalization tables — a novel prompt engineering technique.
- **Verification:** All high-priority discrepancies resolved definitively with code-level evidence. Rust confirmed as sole runtime for hooks (Python HookRegistry is dead code). Template variable dual-syntax conflict confirmed as real.
- **Adversarial:** Execution-based testing found a real bug with two live collision sites that 18 agents of code reading missed. Corrected token budget estimates from ~23-26K to ~36-39K (a 50% underestimate). Partially refuted self-delegation "cognitive isolation" claims — three isolation holes found.
- **Meta-finding:** The three-wave funnel works. Each wave produced insights the previous couldn't. The integration mapper role (agent 3 in each triplicate) consistently found the most architecturally significant insights because it looks at cross-mechanism boundaries.

## Key Principles Summary

- **Discrepancies are valuable.** Don't reconcile by fiat — investigate.
- **Execution > reading.** Code reading identifies mechanisms; execution proves impact.
- **Fresh perspectives require fresh context.** Use `context_depth="none"` for genuine independence.
- **Files are the persistence layer.** Investigation state lives in files, not session context.
- **Many files > one big file.** Split by type (narrative, visual, evidence, summary) for on-demand loading.
- **Every tier keeps its own notes.** Investigators write findings; the lead investigator writes reconciliation; they don't edit each other's work.
- **Pull down the source locally.** You can't investigate what you don't have. Clone the target repos.
- **DOT diagrams are discovery tools.** Forcing findings into a diagram reveals gaps and contradictions.
