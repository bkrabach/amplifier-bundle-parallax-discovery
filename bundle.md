---
bundle:
  name: parallax-discovery
  version: 0.2.1
  description: |
    Multi-agent, multi-pass deep investigation methodology for achieving true
    understanding of complex systems. Uses independent agent perspectives,
    progressive waves of increasing rigor, and execution-based evidence to
    build understanding that no single investigator could achieve alone.

includes:
  - bundle: foundation
  - bundle: parallax-discovery:behaviors/parallax-discovery
---

# Parallax Discovery

Multi-agent, multi-pass deep investigation methodology for complex systems.

Named after astronomical parallax — determining a star's true position by
observing it from multiple angles — the methodology dispatches independent
agents with genuinely different perspectives, then reconciles their findings
to achieve depth that single-perspective investigation cannot.

## The Three-Wave Funnel

Start an investigation with `/discovery`. Proceed through waves as the
methodology directs:

1. **`/discovery`** — Wave 1: Dispatch triplicate teams. Three agents per
   topic — each with fresh context, each from a different angle. The lead
   investigator reconciles findings and tracks discrepancies.

2. **`/verification`** — Wave 2: Resolve discrepancies with code-level
   evidence. Every claim requires `file:line` citations. Focused experts,
   not triplicates — this is targeted, not exploratory.

3. **`/adversarial`** — Wave 3: Execution-based stress testing. Antagonist
   agents write test scripts, run actual code, and attempt to disprove the
   strongest claims. Code reading identifies mechanisms; execution proves impact.

4. **`/synthesis`** — Final: Reconcile all wave findings into a context
   transfer package. Any future session loading the artifacts gains the
   investigation's full understanding without re-running the investigation.

## Five Specialized Agents

- **code-tracer** — Traces HOW things work. Follows execution paths, uses LSP
  for semantic navigation, cites exact `file:line` evidence for every claim.

- **behavior-observer** — Catalogs WHAT exists in practice. Examines 10+ real
  instances, quantifies patterns, distinguishes what actually exists from what
  documentation claims should exist.

- **integration-mapper** — Maps WHERE things connect. Finds cross-boundary
  composition effects and emergent behavior that single-perspective agents miss.
  Consistently produces the most architecturally significant insights.

- **lead-investigator** — Reconciles findings after each wave. Tracks
  discrepancies by ID, identifies cross-cutting insights, never reconciles by
  fiat — discrepancies are information, not failures.

- **antagonist** — Adversarial verifier. Receives no prior findings, attempts
  to disprove claims through execution. In the foundational investigation,
  proved two live collision sites in production that 18 agents of code reading
  across two waves could not determine.

## When to Use

**Use Parallax Discovery when:**
- You need true understanding of a complex system, not a quick answer
- The system has multiple interacting mechanisms or cross-cutting concerns
- Documentation may be incomplete, outdated, or misleading
- Previous investigation attempts produced confident but wrong conclusions
- You're making architectural decisions that depend on how things actually work

**Don't use it when:**
- You need a quick factual answer (use direct search or a focused agent)
- The question is narrow and well-defined
- The cost of being wrong is low

Parallax Discovery is expensive — it dispatches many agents across multiple
waves. Use it when the cost of misunderstanding exceeds the cost of thorough
investigation.

<!-- The full methodology (methodology.md) is mode-gated and loads when any wave mode
     (/discovery, /verification, /adversarial, /synthesis) is active. The workflow
     overview above tells the LLM how to enter the pipeline via /discovery. -->

