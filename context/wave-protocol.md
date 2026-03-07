# Wave Protocol

## Overview

Parallax Discovery proceeds through a series of waves, each with a distinct purpose, structure, and rigor level. The waves form a funnel: broad discovery narrows to focused verification, then to adversarial stress testing, and finally to synthesis.

Between waves, the lead investigator reconciles findings and the user steers via approval gates. This protocol defines exactly what happens in each wave and between them.

## Wave 1 — Discovery Protocol

**Purpose:** Cast a wide net. Build initial understanding across all investigation topics through independent multi-perspective exploration.

**Structure:**

1. **Establish the investigation workspace**
   - Create the `.investigation/` directory structure
   - Clone or submodule all target repositories locally
   - Define the investigation topics (mechanisms, subsystems, or questions to explore)

2. **Dispatch triplicate teams**
   - For each topic, dispatch three agents with distinct roles:
     - Code Tracer (HOW) — traces execution paths, cites file:line
     - Behavior Observer (WHAT) — examines 10+ real instances, catalogs patterns
     - Integration Mapper (WHERE/WHY) — maps cross-mechanism boundaries
   - Each agent gets fresh context (`context_depth="none"`) — no shared assumptions
   - Each agent writes to its own isolated directory

3. **Collect artifacts**
   - Each agent produces its standard artifact set (findings, evidence, diagrams, unknowns)
   - No agent reads another agent's output — independence is preserved
   - The wave is complete when all agents have written their artifacts

**Expected output per team:** 3 independent sets of findings, 3 DOT diagrams, 3 unknowns files, plus role-specific artifacts (catalogs, integration maps, evidence files).

**Quality signal:** If all three agents produce nearly identical findings, the topic may be too simple for the triplicate pattern. If all three produce wildly different findings, the topic is complex and the triplicate is earning its cost.

## Wave 2 — Verification Protocol

**Purpose:** Resolve specific discrepancies and unknowns identified during Wave 1 reconciliation. Every claim must be backed by code-level evidence.

**Structure:**

1. **Review the reconciliation**
   - Read the lead investigator's Wave 1 reconciliation notes
   - Identify all discrepancies (agents that disagree) and unknowns (questions no agent could answer)
   - Prioritize: HIGH (affects design decisions), MEDIUM (important but not blocking), LOW (nice to know)

2. **Dispatch focused experts**
   - For each high-priority discrepancy or unknown, dispatch 1-2 focused agents
   - Agents are chosen for their specific expertise matching the discrepancy type
   - Code-level discrepancies get code-tracing agents; behavioral questions get research agents
   - Triplicates are typically not needed — verification is targeted, not exploratory

3. **Require evidence**
   - Every resolution MUST include `evidence.md` with file:line citations
   - Claims without code-level evidence are marked as "unresolved" and may feed Wave 3
   - "I read the code and it looks like X" is not evidence — "file.py:42 shows X because [specific logic]" is evidence

4. **Collect resolutions**
   - Each discrepancy gets a clear verdict: RESOLVED, PARTIALLY RESOLVED, or UNRESOLVED
   - New findings discovered during verification are documented as new items

**Expected output per discrepancy:** A focused findings document with definitive verdict and supporting evidence.md with file:line citations.

## Wave 3 — Adversarial Protocol

**Purpose:** Stress-test the strongest claims from Waves 1-2 using execution-based evidence. The adversarial wave exists to find where the understanding is wrong.

**Structure:**

1. **Select challenges**
   - Choose the highest-confidence claims from the consolidated understanding
   - For each claim, formulate a challenge: "Prove this claim is wrong" or "Find where this breaks"
   - Adversarial agents receive NO prior findings — they investigate from scratch

2. **Dispatch antagonist agents**
   - Each challenge gets an antagonist agent with full tool access including bash execution
   - The agent's sole purpose is to disprove the claim
   - Framing matters: "Find cases where X is NOT true" produces better results than "Verify X is true"

3. **Require execution evidence**
   - Antagonist agents write test scripts, run actual code, and capture output
   - Execution output is the primary evidence — not code reading, not documentation
   - If a claim survives adversarial testing, it's promoted to highest confidence
   - If a claim fails, the failure is documented with execution proof

4. **Document results**
   - Each challenge produces: findings, test scripts (in `test-scripts/`), and execution output (in `execution-output/`)
   - Results are categorized: CONFIRMED (claim survived), REFUTED (claim disproved), PARTIALLY REFUTED (claim needs qualification), CORRECTED (claim was directionally right but quantitatively wrong)

**Why adversarial framing works:** In the foundational investigation, 18 agents across two waves READ the `deep_merge` code and identified the list-replacement behavior. None could determine whether it actually breaks anything in practice. A single antagonist agent running actual tests proved two live collision sites in production bundle compositions. Code reading identifies mechanisms; execution proves impact.

## Synthesis Protocol

**Purpose:** Reconcile all wave findings into a coherent, transferable deliverable set.

**Structure:**

1. **Consolidate findings**
   - Read ALL artifacts from all waves — discovery, verification, adversarial
   - Identify the final state of every claim: confirmed, refuted, corrected, or still unknown
   - Merge verified findings into a unified understanding document

2. **Produce deliverables**
   - **Unified understanding** — what we now KNOW, organized by topic, with confidence levels
   - **Architecture diagram** — consolidated DOT diagram showing the complete picture
   - **Open questions** — what remains unknown after all waves, prioritized for future investigation
   - **Methodology notes** — what worked and didn't work in this investigation (meta-learning)

3. **Package for context transfer**
   - The synthesis output should serve as a context transfer package — any future session can load it and have the investigation's full understanding
   - Keep individual files focused and under reasonable token limits
   - Include cross-references between deliverables

## Between-Wave Protocol

The work between waves is where the most critical decisions happen.

### Lead Investigator Reconciliation

After each wave completes, the lead investigator:

1. **Reads ALL artifacts** from the wave — every agent's findings, evidence, unknowns, and diagrams
2. **Identifies cross-cutting insights** — findings that appear across multiple agents or teams
3. **Tracks discrepancies** — where agents disagree, with specific references to each agent's claim
4. **Does NOT reconcile by fiat** — the lead investigator marks discrepancies for investigation, never picks the "more plausible" answer. Reconciling by fiat destroys the signal that discrepancies carry.
5. **Produces a reconciliation document** with:
   - Unified understanding (what all agents agree on)
   - Discrepancy list with priority ratings
   - Unknowns consolidated from all agents
   - Recommendations for the next wave

### Approval Gates

Between each wave, an approval gate pauses execution for user review:

- The user reads the reconciliation and can steer the investigation
- Steering options: "Also investigate X", "Skip to synthesis", "Add these topics", "Discrepancy D-03 needs a triplicate team, not a single agent"
- The approval gate is the primary course-correction mechanism

### Discrepancy Tracking

Discrepancies are tracked explicitly across waves:

- Each discrepancy gets an ID (D-01, D-02, etc.)
- Status progression: IDENTIFIED → UNDER INVESTIGATION → RESOLVED / UNRESOLVED
- Resolution includes: which agent resolved it, what evidence, and what the verdict was
- Unresolved discrepancies from Wave 2 may become Wave 3 challenges

## Re-Run Protocol

A Parallax Discovery investigation can be re-invoked with different configuration:

- **The investigation workspace persists between runs.** A second run reads the first run's artifacts as context.
- **Common re-run scenarios:**
  - The original scope was too narrow — re-run with additional topics
  - The original scope was too broad — re-run focused on the most important subset
  - New questions emerged — re-run targeting the new questions, with previous findings as background
  - The original question was wrong — re-run with corrected framing

Re-runs are a feature, not a failure. Sometimes a complete Parallax Discovery reveals that the original question needed reframing. A fresh run with corrected framing, informed by the first run's artifacts, produces better results than trying to patch the original investigation.

## Three-Level Course Correction

Course correction happens at three granularities:

### Within a wave — Let it run

Don't intervene mid-wave. Mid-wave corrections inject bias into the triplicate pattern — if you course-correct agents mid-investigation, you contaminate later agents with early results. The whole point of dispatching three agents independently is to get three genuinely independent perspectives.

**Exception:** If an agent is clearly stuck (wrong repo, broken tools, infinite loop), cancel and re-dispatch. This is not course correction — it's error recovery.

### Between waves — Steer via gates

Approval gates are the primary steering mechanism. This is where the most valuable corrections happen because they're informed by a full wave of evidence. The lead investigator's reconciliation provides the information; the user's approval message provides the direction.

### After runs — Re-invoke

Sometimes the whole framing needs to change. A complete re-invocation with different inputs, informed by the previous run's artifacts, is the right response. Don't try to patch — re-frame and re-run.
