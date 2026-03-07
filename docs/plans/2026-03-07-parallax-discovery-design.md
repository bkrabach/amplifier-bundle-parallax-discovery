# Parallax Discovery Design

## Goal

Create a reusable Amplifier bundle that captures a multi-agent, multi-pass deep investigation methodology for achieving true understanding of complex systems — named after the astronomical technique of determining true position through multiple observation angles.

## Background

Understanding complex software systems is hard. Documentation lies, assumptions compound, and single-perspective analysis misses cross-cutting concerns. Traditional approaches — reading docs, tracing code, asking experts — each produce partial pictures that can be confidently wrong.

Parallax Discovery was developed and proven through a real investigation of the Amplifier ecosystem itself: 18 agent investigations across 3 waves, producing 80+ artifact files, 10+ DOT diagrams, confirmed bugs, and corrected architectural understanding that no single investigator could have achieved alone.

### Evidence the Methodology Works

**Wave 1 — Discovery (18 agents, triplicate pattern across 6 mechanisms):**
Every team had unique discoveries per agent. The integration mapper role consistently found the most architecturally significant insights. Gamma-3 found two confirmed bugs that neither Gamma-1 nor Gamma-2 caught. Delta-3 articulated the governing architectural principle ("config flows, state doesn't") that neither Delta-1 nor Delta-2 identified.

**Wave 2 — Verification (6 focused agents resolving specific discrepancies):**
All 6 discrepancies resolved definitively with code-level evidence. Rust confirmed as sole runtime for hooks (Python HookRegistry is dead code). Template variable dual-syntax conflict confirmed as real. `agent: "self"` resolution path fully traced through 4 repos.

**Wave 3 — Adversarial (4 execution-based challenges):**
Found a real bug in `deep_merge` — list replacement silently drops config in live bundle compositions (two production collision sites confirmed). Corrected token budget estimates from ~23-26K to ~36-39K. Partially refuted self-delegation "cognitive isolation" claims — three isolation holes found including shared `ContentDeduplicator` and missing system prompt.

**Key meta-finding:** The three-wave funnel works. Discovery (triplicate, broad) → Verification (focused, code-level) → Adversarial (execution-based). Each wave builds on the previous. Execution-based evidence catches what code reading misses.

## Approach

Capture the methodology as a standard Amplifier thin bundle containing skills (progressive-reveal knowledge), modes (phase enforcement), agents (investigation roles), recipes (orchestration), and context files (deep knowledge). The bundle is self-contained and reusable — load it when you need to deeply understand any complex system.

The bundle is built using Amplifier's own specialist agents: recipe author for recipe design and iteration, result validator for outcome verification, session analyst for failure diagnosis, and foundation expert for bundle structure, agent descriptions, and validation recipe compliance.

## Architecture

### Bundle Structure

```
amplifier-bundle-parallax-discovery/
├── bundle.md                    # Thin bundle: includes foundation + parallax-discovery behavior
├── behaviors/
│   └── parallax-discovery.yaml  # Mounts all modes, tools, hooks for the methodology
├── agents/
│   ├── code-tracer.md           # Role 1: traces actual code execution paths
│   ├── behavior-observer.md     # Role 2: observes patterns from real artifacts
│   ├── integration-mapper.md    # Role 3: maps cross-mechanism boundaries
│   ├── lead-investigator.md     # Reconciliation: synthesizes findings across agents
│   └── antagonist.md            # Adversarial: challenges claims with execution evidence
├── modes/
│   ├── discovery.md             # Wave 1: broad multi-agent exploration
│   ├── verification.md          # Wave 2: focused code-level deep dives
│   ├── adversarial.md           # Wave 3: execution-based stress testing
│   └── synthesis.md             # Final: reconcile and produce deliverables
├── skills/
│   └── parallax-methodology/
│       └── SKILL.md             # The methodology knowledge (progressive reveal)
├── context/
│   ├── methodology.md           # Core Parallax Discovery methodology
│   ├── triplicate-pattern.md    # Why 3 agents per topic, the three roles
│   ├── artifact-strategy.md     # File-based notes, isolation, DOT diagrams, evidence
│   └── wave-protocol.md         # Discovery → Verification → Adversarial → Synthesis
├── recipes/
│   ├── parallax-discovery.yaml  # Outer orchestration recipe (staged, with approval gates)
│   └── parallax-wave.yaml       # Sub-recipe for a single investigation wave
├── templates/
│   └── investigation-workspace/ # Template for .investigation/ directory structure
└── docs/
    └── plans/                   # Design and implementation plans
```

### How Components Fit Together

```
User: "Run a Parallax Discovery on this system"
        │
        ▼
  ┌────────────┐
  │ bundle.md  │  Thin bundle → includes foundation + parallax-discovery behavior
  └─────┬──────┘
        │ composes
        ▼
  ┌──────────────────────────┐
  │ parallax-discovery.yaml  │  Behavior → mounts modes, skills, hooks, agents
  │       (behavior)         │
  └─────┬──────────┬─────┬──┘
        │          │     │
   ┌────┘    ┌─────┘     └─────┐
   ▼         ▼                 ▼
 Modes     Skill            Agents
 (phase    (progressive     (investigation
 enforce-   reveal           roles, dispatched
 ment)      knowledge)       by recipes)
   │                           │
   └───────────┬───────────────┘
               ▼
         ┌──────────┐
         │ Recipes  │  Orchestrate the waves, approval gates between phases
         └──────────┘
               │
               ▼
         ┌──────────┐
         │ Artifacts │  .investigation/ workspace with isolated agent directories,
         └──────────┘  findings, evidence, DOT diagrams, reconciliation notes
```

## Components

### The Skill — Parallax Discovery Methodology

Follows the AgentSkills specification with three-tier progressive reveal:

**Level 1 — Metadata (~100 tokens, always visible):**

```yaml
name: parallax-discovery
description: >
  Multi-agent deep investigation methodology. Use when you need true
  understanding of a complex system through multiple perspectives,
  progressive depth, and execution-based verification.
```

**Level 2 — Full content (~2-3K tokens, loaded on demand):**

- The three-wave funnel: Discovery → Verification → Adversarial → Synthesis
- The triplicate pattern: Code Tracer (HOW), Behavior Observer (WHAT), Integration Mapper (WHERE/WHY)
- The artifact strategy: isolated directories, DOT diagrams, evidence files, unknowns files
- The reconciliation protocol: track discrepancies, investigate independently — never reconcile by fiat
- The execution principle: code reading identifies mechanisms; execution proves impact
- The progressive-reveal principle: each wave builds on the previous, informed by discrepancies and unknowns
- The notes protocol: every tier keeps its own isolated notes files
- The "pull down the source locally" principle: you cannot deeply investigate what you do not have local access to

**Level 3 — Companion files (loaded as needed):**

- `triplicate-roles.md` — detailed guidance for each of the three agent roles
- `artifact-templates.md` — template structures for findings.md, unknowns.md, evidence.md, diagram.dot
- `reconciliation-guide.md` — how to identify discrepancies, categorize them, and plan follow-up
- `wave-protocols.md` — detailed protocol for each wave type (discovery, verification, adversarial, synthesis)

### The Modes — Investigation Phase Enforcement

Four modes with a strict linear progression: `/discovery` → `/verification` → `/adversarial` → `/synthesis`.

All four modes use `default_action: allow`. Investigation inherently requires reading, writing, searching, and executing — agents must write notes, findings, diagrams, and evidence files to their isolated investigation directories. Enforcement comes through guidance and agent instructions (telling agents what TO do) and the strict transition graph (preventing phase skipping). This follows the dev-machine pattern for collaborative/creative phases.

**`/discovery` — Wave 1: Broad Multi-Agent Exploration**

- `default_action: allow`
- Guidance: load the parallax-methodology skill, establish the investigation workspace, dispatch triplicate agent teams per topic, write findings to isolated directories
- Key instruction: "Write ALL findings to your assigned investigation directory. Do NOT modify files in the target system being investigated."
- Gate out: investigation workspace has findings from all dispatched teams → transition to `/verification`

**`/verification` — Wave 2: Focused Code-Level Deep Dives**

- `default_action: allow`
- Guidance: review the lead investigator's reconciliation notes, identify discrepancies, dispatch focused expert agents per discrepancy, require file:line evidence for every claim
- Gate in: reconciliation notes exist with identified discrepancies
- Gate out: all high-priority discrepancies resolved with evidence → transition to `/adversarial`

**`/adversarial` — Wave 3: Execution-Based Stress Testing**

- `default_action: allow`
- Guidance: challenge claims with execution evidence, write test scripts, run actual code, verify claims against reality
- Gate in: verification findings exist
- Gate out: adversarial results documented → transition to `/synthesis`

**`/synthesis` — Final: Reconcile and Produce Deliverables**

- `default_action: allow`
- Guidance: reconcile all wave findings into the final deliverable set
- Gate in: adversarial results exist
- Key instruction: "Produce the final deliverable set that can serve as a context transfer package for any future session."

### The Agents — Investigation Roles

Five specialized agents, each with a distinct perspective. Agent descriptions below are design sketches — actual implementation will be driven by foundation expert for proper WHY/WHEN/WHAT/HOW descriptions and validation recipe compliance.

**`code-tracer.md` — The HOW Agent**

- `model_role: coding`
- Tools: filesystem, search, bash, LSP
- Traces ACTUAL code execution paths. For every finding, cites exact file path and line numbers. Uses LSP (hover, goToDefinition, findReferences) where possible.
- Writes to assigned directory: findings.md, evidence.md, diagram.dot, unknowns.md

**`behavior-observer.md` — The WHAT Agent**

- `model_role: research`
- Tools: filesystem, search, bash
- Observes BEHAVIORAL PATTERNS by examining many real artifacts — reads at least 10 actual instances of whatever it investigates. Documents structure, patterns, and anti-patterns.
- Writes to assigned directory: findings.md, catalog.md, patterns.md, diagram.dot, unknowns.md

**`integration-mapper.md` — The WHERE/WHY Agent**

- `model_role: reasoning`
- Tools: filesystem, search, bash, LSP
- Maps how things INTEGRATE across boundaries. Finds what the other two agents miss — cross-cutting concerns, composition effects, design implications. Asks for every mechanism: how does it compose with every other mechanism?
- Writes to assigned directory: integration-map.md, cross-boundary analysis, diagram.dot, unknowns.md

**`lead-investigator.md` — The Reconciliation Role**

- `model_role: reasoning`
- Reconciles findings from multiple investigator agents. Identifies cross-cutting insights, tracks discrepancies (marks for follow-up — never reconciles by fiat). Produces reconciliation documents. Keeps its own notes.

**`antagonist.md` — The Adversarial Role**

- `model_role: critique`
- Tools: full access including bash execution
- Challenges claims with execution-based evidence. Writes test scripts, runs actual code, produces execution output as proof. The antagonist's job is to find where the understanding is wrong.

### The Recipes — Investigation Orchestration

**`parallax-discovery.yaml` — Outer Orchestration**

A staged recipe with approval gates between waves:

- **Stage 1 (Discovery):** Sets up the investigation workspace. Dispatches triplicate agent teams per topic. Collects artifacts into isolated directories.
- **Approval gate:** Lead investigator reviews findings and produces reconciliation with discrepancy list. User confirms the discrepancy list and can redirect: "Also investigate Y", "Skip to synthesis", "Add these topics to Wave 2."
- **Stage 2 (Verification):** Dispatches focused expert agents per discrepancy from the reconciliation. Requires code-level evidence for every resolution.
- **Approval gate:** Lead investigator reviews resolutions. User confirms remaining open items.
- **Stage 3 (Adversarial):** Dispatches antagonist agents with execution-based challenges against the strongest claims.
- **Approval gate:** User reviews adversarial results.
- **Stage 4 (Synthesis):** Produces the final artifact collection — the context transfer package.

**`parallax-wave.yaml` — Sub-Recipe for a Single Wave**

- Takes context: target topics, agent role assignments, output directory
- Foreach loop over topics, dispatching the triplicate team per topic
- Collects results and produces the wave summary

**Key recipe design decisions:**

- `agent: "self"` for investigation sessions — fresh context per the dev-machine pattern
- File-based state — the investigation workspace IS the state machine
- Approval gates between waves — human reviews discrepancies before next wave
- Course corrections happen between waves via approval gate messages, not mid-wave
- Re-runs supported — new recipe invocation with different config reads previous artifacts as context

Recipe YAML will be designed by recipe author agent, validated by result validator, and iterated with session analyst until recipes achieve their goals consistently.

### The Context Files — Deep Knowledge

Four context files, intentionally split for progressive-reveal token management:

**`context/methodology.md`** — Core Parallax Discovery methodology: what it is and why it exists, the three governing principles (multi-perspective, progressive depth, execution-based evidence), when to use it vs when not to (complex systems needing true understanding, not simple lookups), and the evidence hierarchy: execution evidence > code tracing > documentation > assumption.

**`context/triplicate-pattern.md`** — Why 3 agents minimum and the three roles (Code Tracer, Behavior Observer, Integration Mapper). How to compose triplicates: which agent types for which roles. Evidence from our own investigation proving the pattern's value. When to use triplicates (broad discovery waves) vs focused experts (narrow verification).

**`context/artifact-strategy.md`** — Directory isolation per agent (why and how). File types and their purposes: findings.md, unknowns.md, evidence.md, diagram.dot. The notes protocol: every tier keeps its own isolated notes. DOT diagrams as discovery tools, not just documentation. Naming conventions and directory structure templates. The "pull down the source locally" principle — you cannot investigate what you do not have.

**`context/wave-protocol.md`** — Detailed protocol for each wave type (discovery, verification, adversarial, synthesis). The between-wave protocol: reconciliation, discrepancy tracking, course correction via approval gate messages. The re-run protocol: how to invoke again with different inputs informed by previous run.

## Data Flow

```
Wave 1 (Discovery)
  │  Dispatch: 3 agents × N topics → 3N agent sessions
  │  Each agent writes to: .investigation/wave-1/{team}/{agent}/
  │  Artifacts: findings.md, evidence.md, unknowns.md, diagram.dot
  ▼
Lead Investigator Reconciliation
  │  Reads: all Wave 1 artifacts
  │  Writes: .investigation/wave-1/reconciliation/
  │  Produces: cross-cutting insights, discrepancy list, unknowns
  ▼
Approval Gate → User reviews, optionally redirects
  ▼
Wave 2 (Verification)
  │  Dispatch: 1-2 focused agents per discrepancy
  │  Each writes to: .investigation/wave-2/{discrepancy}/
  │  Artifacts: findings.md, evidence.md (file:line required)
  ▼
Lead Investigator Reconciliation
  │  Reads: Wave 1 reconciliation + Wave 2 findings
  │  Writes: .investigation/wave-2/reconciliation/
  ▼
Approval Gate → User reviews
  ▼
Wave 3 (Adversarial)
  │  Dispatch: antagonist agents per high-confidence claim
  │  Each writes to: .investigation/wave-3/{challenge}/
  │  Artifacts: findings.md, test scripts, execution output
  ▼
Wave 4 (Synthesis)
  │  Reads: ALL prior wave artifacts
  │  Writes: .investigation/final/
  │  Produces: context transfer package, unified architecture diagram,
  │            corrected understanding document, open questions
  ▼
Final Deliverables
```

## Course Correction Strategy

Three levels of course correction, each at the appropriate granularity:

**Within a wave (micro-level):** Let the recipe run its course. Mid-wave corrections would inject bias into the triplicate pattern — if you course-correct agents mid-investigation, you contaminate later agents with early results. The whole point of dispatching three agents independently is to get three genuinely independent perspectives.

**Between waves (macro-level):** Approval gates are the primary steering mechanism. The lead investigator produces a reconciliation with recommendations. The user's approval message can include redirections: "Also investigate X in Wave 2", "Discrepancy D-03 needs a triplicate team, not a single agent", "Skip adversarial — we have enough confidence." This is where the most valuable corrections happen because they're informed by a full wave of evidence.

**After a full run (meta-level):** Re-invoke the recipe with different inputs and configuration. The investigation workspace persists between runs — a second run can read the first run's artifacts as context. Sometimes a complete Parallax Discovery reveals that the original question was wrong, or the target scope was too narrow or too broad. A fresh run with corrected framing is the right response.

## Development & Validation Strategy

The bundle is built using Amplifier's own specialist agents and validation infrastructure:

**Recipe development:**
- Recipe author designs each recipe (parallax-discovery.yaml, parallax-wave.yaml) using its schema knowledge
- Recipes are run through actual execution against a test target
- Result validator reviews each run against the desired input/outcome
- Session analyst diagnoses any execution failures
- Iterate until recipes achieve their goal consistently

**Bundle and agent validation:**
- Foundation expert consults on bundle structure, agent descriptions (WHY/WHEN/WHAT/HOW pattern), context file organization, thin bundle pattern compliance
- Foundation expert runs the bundle validation recipe (`amplifier:recipes/validate-bundle-repo.yaml`) against the bundle to ensure best practices
- Agent descriptions follow the patterns that foundation expert recommends
- Modes follow the patterns discovered during the investigation (superpowers-style enforcement for strict transition graph, dev-machine-style guidance within each phase)

**Skills validation:**
- Skills follow the AgentSkills specification (verified during our investigation)
- Progressive reveal tested: metadata visible at all times, content loaded on demand
- Token budget verified against Wave 3 findings (~36-39K base overhead — context files must be lean)

## Testing Strategy

**Functional validation:** Run the complete Parallax Discovery recipe against a known target (e.g., one of the Amplifier ecosystem modules already investigated). Verify that all four waves execute, approval gates pause correctly, agents write to correct directories, and the final synthesis produces a coherent deliverable set.

**Triplicate verification:** Confirm that dispatched triplicates produce genuinely independent findings by checking artifact content for unique discoveries per agent (not three copies of the same analysis).

**Recipe iteration:** Use the recipe author → result validator → session analyst loop to iterate on recipe YAML until execution is reliable and consistent.

**Bundle validation:** Run `validate-bundle-repo.yaml` and any agent validation recipes to confirm structural compliance with Amplifier conventions.

## Open Questions

1. Should the investigation workspace template be a recipe step that generates the directory structure, or a mode-guidance instruction that tells the lead investigator how to set it up?
2. Should the JSONL event sink hook (proven working in Wave 3 with 23/23 tests passing) be included in the bundle for investigation observability?
3. How should the final synthesis deliverables be structured for maximum context-transfer value to future sessions?
4. Should there be a "quick" variant that does a single-wave discovery without the full funnel, for simpler investigations?

## References

**Investigation artifacts (the evidence this methodology was proven on):**
- Full investigation workspace: `/home/bkrabach/dev/resolve-stabilize/.investigation/`
- Wave 1 v2 reconciliation: `.investigation/wave-1-v2-preliminary/foreman-notes/v2-reconciliation.md`
- Wave 2 reconciliation: `.investigation/wave-2-deep-dive/foreman-notes/wave2-reconciliation.md`
- Wave 3 reconciliation: `.investigation/wave-3-antagonistic/foreman-notes/wave3-reconciliation.md`
- Process notes: `.investigation/wave-1-v2-preliminary/foreman-notes/process-notes.md`

**Amplifier ecosystem repos used during the investigation:**
- `amplifier-core` — Rust kernel with PyO3 bindings
- `amplifier-foundation` — Foundation bundle, bundle loading, composition
- `amplifier-bundle-recipes` — Recipe execution engine (tool-recipes module)
- `amplifier-module-tool-skills` — Skills tool module source
- `amplifier-bundle-modes` — Modes bundle (hooks-mode + tool-mode)
- `amplifier-bundle-skills` — Skills bundle
- `amplifier-bundle-superpowers` — Superpowers workflow bundle
- `amplifier-bundle-dev-machine` — Dev-machine meta-bundle (the inspiration for this methodology)
- `amplifier-app-cli` — Reference CLI app (session spawning, capability registration)
- `amplifier-bundle-attractor` — Pipeline engine and orchestrator modules