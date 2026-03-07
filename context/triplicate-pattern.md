# The Triplicate Pattern

## Why Three Agents Minimum

A single agent investigating a topic produces a plausible narrative. It reads code, follows logic, and writes a coherent story. The problem is that plausible narratives can be confidently wrong — the agent doesn't know what it didn't look at.

In the foundational Parallax Discovery investigation, every triplicate team had at least one agent that found something the other two missed:

| Team | Agent 3 Unique Finds |
|------|---------------------|
| **Gamma** | Two confirmed bugs: `deep_merge` replaces lists silently; `@` prefix resolution failure |
| **Delta** | "Config flows, state doesn't" — the governing architectural principle |
| **Epsilon** | Code-level verification of mode non-propagation (resolved a discrepancy from agents 1-2) |
| **Zeta** | Three-tier event emitter model; cross-session event gap confirmed |

Agent 2 (Behavior Observer) also consistently found things Agent 1 missed:

- **Gamma-2:** Thin bundle prevalence is 58%, not universal — busted a prior assumption
- **Delta-2:** Context sink pattern — heavy agents silently load ~1,890 lines
- **Epsilon-2:** Anti-rationalization tables — a novel prompt engineering technique
- **Zeta-2:** ~30K extra tokens per 50-call session from ephemeral injection — quantified cost

**The verdict from the investigation:** The 3× token cost of triplicates is justified by the quality of discoveries. Agents 2 and 3 consistently found things agent 1 missed, including two confirmed bugs and multiple architectural insights that changed design decisions.

## The Three Roles

Each agent in a triplicate has a distinct role that determines what it looks for and how it looks.

### Code Tracer — HOW

The Code Tracer answers: "How does this actually work in the code?"

**Approach:**
- Traces actual code execution paths, not documentation or comments
- Uses LSP operations (goToDefinition, findReferences, hover) for precise navigation
- Cites exact file paths and line numbers for every claim
- Follows the implementation through function calls, conditionals, and error paths

**Produces:**
- `findings.md` — main analysis with code-level narrative
- `evidence.md` — file:line citations for every claim
- `diagram.dot` — GraphViz diagram of execution flow or architecture
- `unknowns.md` — what couldn't be determined and why

**Best agent types for this role:** Agents with strong code navigation skills — those comfortable with LSP, grep, and following code through multiple files and repositories.

### Behavior Observer — WHAT

The Behavior Observer answers: "What does this actually look like in practice?"

**Approach:**
- Examines many real instances (10+ artifacts minimum) of whatever it investigates
- Catalogs structure, patterns, and anti-patterns from actual usage
- Quantifies — counts instances, measures sizes, categorizes types
- Looks at what exists, not what the documentation says should exist

**Produces:**
- `findings.md` — main analysis with behavioral observations
- `catalog.md` — structured inventory of instances examined
- `patterns.md` — cross-cutting patterns and anti-patterns observed
- `diagram.dot` — GraphViz diagram of relationships or taxonomy
- `unknowns.md` — what couldn't be determined and why

**Best agent types for this role:** Agents with research orientation — those comfortable reading many files, building catalogs, and identifying patterns across instances.

### Integration Mapper — WHERE/WHY

The Integration Mapper answers: "Where do things connect, and why does that matter?"

**Approach:**
- Maps how mechanisms integrate across boundaries
- For every mechanism, asks: "How does this compose with every other mechanism?"
- Finds what the other two agents miss — cross-cutting concerns, composition effects, emergent behavior
- Looks at the spaces between mechanisms, not just within them

**Produces:**
- `integration-map.md` — comprehensive cross-boundary analysis
- Cross-boundary findings specific to the investigation topic
- `diagram.dot` — GraphViz diagram of integration points and data flow
- `unknowns.md` — what couldn't be determined and why

**Best agent types for this role:** Agents with strong reasoning and architectural thinking — those comfortable synthesizing across multiple subsystems and identifying design implications.

**The Integration Mapper consistently produces the most architecturally significant insights** because it looks at boundaries rather than internals. In the foundational investigation, every team's agent 3 found cross-cutting concerns that agents 1 and 2 missed entirely.

## When to Use Triplicates vs Focused Experts

### Use triplicates (3 agents per topic) when:

- **Broad discovery** — Wave 1, exploring a new topic for the first time
- **Complex mechanisms** — the topic has multiple facets that benefit from different angles
- **High stakes** — the cost of missing something exceeds the cost of the extra agents
- **Cross-cutting concerns** — the topic interacts with many other parts of the system

### Use focused experts (1-2 agents per topic) when:

- **Narrow verification** — Wave 2, resolving a specific discrepancy with code-level evidence
- **Well-scoped questions** — "Does function X handle case Y?" doesn't need three perspectives
- **Code-level tracing** — a single agent with LSP skills can definitively trace an execution path
- **Follow-up investigation** — the broad shape is known; you need depth on a specific point

## Agent Selection Guidance

The three roles define WHAT each agent does, but WHICH agent you assign to each role matters:

- **Match agent expertise to investigation target.** An agent specialized in recipe engineering will produce deeper findings when investigating a recipe engine than a general-purpose agent.
- **Vary agent types across the triplicate.** Using the same agent type three times gives you three similar perspectives. Using different types gives you genuinely different angles.
- **The Integration Mapper benefits from broad knowledge.** Agents with cross-system awareness find more integration points than narrow specialists.
- **For verification waves,** match the agent to the discrepancy type. Code-level discrepancies need code-tracing agents. Behavioral discrepancies need research-oriented agents.

## Fresh Context Is Non-Negotiable

Every agent in a triplicate must be dispatched with fresh context (`context_depth="none"`). This ensures:

- No agent inherits another agent's biases or preliminary conclusions
- Each agent forms its own understanding from primary sources
- Discrepancies between agents reflect genuine differences in perspective, not information cascading
- The lead investigator receives three truly independent viewpoints to reconcile

If agents share context, you get three variations of the same narrative, not three independent perspectives. The entire value of the triplicate pattern depends on genuine independence.
