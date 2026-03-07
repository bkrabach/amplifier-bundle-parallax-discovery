# Parallax Discovery Bundle — Implementation Plan

> **Execution:** Use the subagent-driven-development workflow to implement this plan.

**Goal:** Build the `amplifier-bundle-parallax-discovery` bundle — a reusable Amplifier bundle that captures the Parallax Discovery multi-agent investigation methodology.
**Architecture:** Thin bundle (includes foundation + one behavior YAML). The behavior mounts modes, skills, hooks, agents, and context. Recipes orchestrate the multi-wave investigation workflow with approval gates between waves.
**Tech Stack:** Amplifier bundle ecosystem — Markdown (agents, modes, context), YAML (behavior, recipes, skill frontmatter), GraphViz DOT (diagrams).

**Working directory:** `/home/bkrabach/dev/resolve-stabilize/amplifier-bundle-parallax-discovery/`

**Design document:** `docs/plans/2026-03-07-parallax-discovery-design.md`

**Reference bundles (study these for conventions):**
- `amplifier-bundle-superpowers` — gold standard for behavior YAML, agent descriptions, mode files, skill files, recipe patterns
- `amplifier-bundle-dev-machine` — gold standard for context files, thin bundle with behavior + modes + agents
- `amplifier-bundle-modes` — reference for mode file frontmatter and tool policy conventions

**Source material for context file content:**
- `/home/bkrabach/dev/resolve-stabilize/.investigation/` — the full investigation workspace with 80+ artifact files across 3 waves

---

## Chunk 1: Foundation — Context Files & Skill

These are pure content files with no dependencies on other bundle components. They establish the knowledge base that agents, modes, and recipes will reference via `@parallax-discovery:context/<name>.md`. The skill provides progressive-reveal access to the methodology.

**All context files are plain Markdown.** No frontmatter. They are referenced in the behavior YAML's `context.include` section and by agents via `@parallax-discovery:context/<name>.md` @-mentions.

**The skill follows the AgentSkills specification.** It lives at `skills/parallax-methodology/SKILL.md` with YAML frontmatter (name, description) and a Markdown body. Study the pattern in `amplifier-bundle-superpowers/skills/parallel-agent-dispatch/SKILL.md` for the exact format.

---

### Task 1.1: Create `context/methodology.md`

**Files:**
- Create: `context/methodology.md`

**Step 1: Write the methodology context file**

Create `context/methodology.md` with the core Parallax Discovery methodology. This is the most important context file — it defines WHAT the methodology is and WHY it exists.

The content must cover these sections (draw from the design document Section "The Context Files" and the investigation artifacts at `.investigation/wave-1-v2-preliminary/foreman-notes/v2-reconciliation.md`):

1. **What Parallax Discovery is** — A multi-agent, multi-pass deep investigation methodology. Named after the astronomical technique of determining true position through multiple observation angles.

2. **Why it exists** — Understanding complex systems is hard. Documentation lies, assumptions compound, single-perspective analysis misses cross-cutting concerns. Traditional approaches (reading docs, tracing code, asking experts) produce partial pictures that can be confidently wrong.

3. **Three governing principles:**
   - **Multi-perspective** — multiple agents at different angles triangulate the real shape of the system
   - **Progressive depth** — each wave builds on the previous, informed by discrepancies and unknowns
   - **Execution-based evidence** — code reading identifies mechanisms; execution proves impact

4. **When to use it** — complex systems needing true understanding, unfamiliar codebases, architectural assessment, pre-integration analysis, any situation where you need to deeply understand something before acting

5. **When NOT to use it** — simple lookups, well-documented APIs, known-good systems, quick bug fixes

6. **The evidence hierarchy:**
   - Execution evidence (ran the code, observed the behavior) — highest confidence
   - Code tracing (read the actual source, cited file:line) — high confidence
   - Documentation (read the docs) — medium confidence
   - Assumption (inferred from patterns) — low confidence, must be flagged as such

7. **The three-wave funnel:** Discovery (triplicate, broad) → Verification (focused, code-level) → Adversarial (execution-based) → Synthesis (deliverables). Each wave narrows scope and increases rigor.

**Guidelines:**
- Keep it under 400 lines (~3K tokens). This is loaded as context on every session.
- Use Markdown headers, bullet points, and brief paragraphs. No code blocks unless illustrating a concept.
- Reference the evidence from our actual investigation: "In a real investigation of the Amplifier ecosystem, 18 agents across 3 waves produced 80+ artifact files, confirmed bugs, and corrected architectural understanding that no single investigator could have achieved alone."

**Step 2: Verify the file exists and is well-formed**

```bash
cd /home/bkrabach/dev/resolve-stabilize/amplifier-bundle-parallax-discovery
wc -l context/methodology.md
head -5 context/methodology.md
```
Expected: File exists, starts with a `# ` Markdown heading, and is under 400 lines.

---

### Task 1.2: Create `context/triplicate-pattern.md`

**Files:**
- Create: `context/triplicate-pattern.md`

**Step 1: Write the triplicate pattern context file**

Create `context/triplicate-pattern.md` covering why 3 agents minimum per topic and the three roles. Draw from the design document and the evidence in `.investigation/wave-1-v2-preliminary/foreman-notes/process-notes.md`.

The content must cover:

1. **Why 3 agents minimum** — every team in our investigation had unique discoveries per agent. One perspective finds mechanisms, another finds patterns, a third finds cross-cutting concerns. Two agents miss what three catch.

2. **The three roles:**
   - **Code Tracer (HOW)** — traces actual code execution paths. Uses LSP, grep, file reads. For every finding, cites exact file path and line numbers. Produces: findings.md, evidence.md, diagram.dot, unknowns.md.
   - **Behavior Observer (WHAT)** — observes patterns from real artifacts by examining many instances (at least 10). Documents structure, patterns, anti-patterns. Produces: findings.md, catalog.md, patterns.md, diagram.dot, unknowns.md.
   - **Integration Mapper (WHERE/WHY)** — maps cross-mechanism boundaries. Finds what the other two miss — composition effects, design implications. Produces: integration-map.md, cross-boundary analysis, diagram.dot, unknowns.md.

3. **Evidence from our investigation:**
   - Gamma-3 (integration mapper) found two confirmed bugs (deep_merge list replacement, @ prefix resolution failure) that neither Gamma-1 nor Gamma-2 caught
   - Delta-3 articulated the governing architectural principle ("config flows, state doesn't") that neither Delta-1 nor Delta-2 identified
   - Epsilon-2 (the admissions-advisor itself, running as behavior observer) discovered anti-rationalization tables — a unique prompt engineering pattern neither Epsilon-1 nor Epsilon-3 found

4. **When to use triplicates** — broad discovery waves where you need comprehensive understanding. Dispatch all three roles per topic.

5. **When to use focused experts instead** — narrow verification of specific discrepancies where you need precise answers, not broad coverage. Dispatch 1-2 domain experts per question.

6. **How to compose triplicates** — which agent types (model_roles) for which roles, how to set up their investigation directories, what artifact outputs to expect.

**Guidelines:**
- Keep under 300 lines (~2K tokens).
- Include a summary comparison table of the three roles.

**Step 2: Verify the file**

```bash
wc -l context/triplicate-pattern.md
head -5 context/triplicate-pattern.md
```
Expected: File exists, starts with `# ` heading, under 300 lines.

---

### Task 1.3: Create `context/artifact-strategy.md`

**Files:**
- Create: `context/artifact-strategy.md`

**Step 1: Write the artifact strategy context file**

Create `context/artifact-strategy.md` covering how investigation artifacts are organized, isolated, and structured. Draw from the design document and actual directory structures in `.investigation/`.

The content must cover:

1. **Directory isolation per agent** — each agent writes to its own isolated directory. No agent reads another agent's findings during the same wave. This prevents contamination. The lead investigator reads ALL findings during reconciliation.

2. **The investigation workspace template:**
   ```
   .investigation/
   ├── wave-1-discovery/
   │   ├── team-<topic-name>/
   │   │   ├── agent-1-code-tracer/
   │   │   │   ├── findings.md
   │   │   │   ├── evidence.md
   │   │   │   ├── unknowns.md
   │   │   │   └── diagram.dot
   │   │   ├── agent-2-behavior-observer/
   │   │   └── agent-3-integration-mapper/
   │   ├── lead-investigator-notes/
   │   └── reconciliation/
   ├── wave-2-verification/
   │   ├── <discrepancy-id>/
   │   └── lead-investigator-notes/
   ├── wave-3-adversarial/
   │   ├── <challenge-id>/
   │   └── lead-investigator-notes/
   └── final/
   ```

3. **File types and their purposes:**
   - `findings.md` — the main analysis document. Numbered findings, each with evidence citations.
   - `evidence.md` — raw evidence: exact file paths, line numbers, code snippets. Every claim in findings.md must have a corresponding evidence item.
   - `unknowns.md` — things the agent could NOT determine. Categorized by severity (critical/high/medium/low). These become inputs for the next wave.
   - `diagram.dot` — GraphViz DOT diagram showing the architecture, data flow, or relationship map of what was investigated. Diagrams are **discovery tools**, not just documentation — creating them forces structured thinking.
   - `catalog.md` — (behavior observer only) structured catalog of all instances examined.
   - `patterns.md` — (behavior observer only) cross-cutting patterns identified.
   - `integration-map.md` — (integration mapper only) map of cross-boundary interactions.

4. **The notes protocol** — every tier keeps its own isolated notes. Agents write to their directories. The lead investigator writes to `lead-investigator-notes/`. The reconciliation goes in `reconciliation/`. This creates an audit trail.

5. **The "pull down the source locally" principle** — you CANNOT deeply investigate what you do not have local access to. Always clone/pull repos before investigating. In a workspace with sibling project directories, add repos as siblings. In a project where you are already in the working directory, create an `ai_context/` or `context/` subdirectory to collect external source material.

6. **Naming conventions** — directories use kebab-case. Files use kebab-case. Prefix team directories with `team-`. Prefix discrepancy investigations with `d01-`, `d02-`, etc. Prefix unknowns with `u01-`, `u02-`, etc.

**Guidelines:**
- Keep under 350 lines (~2.5K tokens).
- Include actual directory structure examples from the `.investigation/` workspace.

**Step 2: Verify the file**

```bash
wc -l context/artifact-strategy.md
head -5 context/artifact-strategy.md
```
Expected: File exists, starts with `# ` heading, under 350 lines.

---

### Task 1.4: Create `context/wave-protocol.md`

**Files:**
- Create: `context/wave-protocol.md`

**Step 1: Write the wave protocol context file**

Create `context/wave-protocol.md` with detailed protocols for each wave type. Draw from the design document "Data Flow" and "Course Correction Strategy" sections.

The content must cover:

1. **Wave 1 — Discovery Protocol:**
   - Set up investigation workspace directory structure
   - Identify N investigation topics from the target system
   - For each topic, dispatch a triplicate team (code tracer + behavior observer + integration mapper)
   - Each agent writes to its isolated directory
   - Lead investigator reads ALL findings and produces reconciliation document
   - Reconciliation identifies: cross-cutting insights, discrepancies between agents (marked for Wave 2, NEVER reconciled by fiat), unknowns needing deeper investigation
   - Expected duration: longest agent session × number of topics (parallel dispatch)

2. **Wave 2 — Verification Protocol:**
   - Input: discrepancy list from Wave 1 reconciliation
   - For each discrepancy, dispatch 1-2 focused experts (not triplicates — these are narrow questions needing precise answers)
   - Every finding MUST include file:line evidence — no documentation-only claims
   - Lead investigator reconciles verification results against Wave 1 findings
   - Produces: resolved discrepancies, remaining unknowns, new findings

3. **Wave 3 — Adversarial Protocol:**
   - Input: high-confidence claims from Waves 1+2
   - For each claim, dispatch an antagonist agent to challenge it with execution-based evidence
   - The antagonist writes actual test scripts, runs code, produces execution output
   - Claims are rated: CONFIRMED / PARTIALLY CONFIRMED / REFUTED
   - Refuted claims generate new investigations in the synthesis phase

4. **Wave 4 — Synthesis Protocol:**
   - Input: ALL prior wave artifacts
   - Produce the final deliverable set:
     - Unified architecture understanding (corrected by all waves)
     - Context transfer document (for future sessions)
     - Open questions (things that remain unknown)
     - Key diagrams (DOT files)

5. **Between-Wave Protocol:**
   - Lead investigator produces reconciliation with recommendations
   - User reviews and can redirect via approval gate messages
   - Possible redirections: "Also investigate X", "Skip to synthesis", "Add topic Y", "Promote discrepancy D-03 to triplicate team"
   - Course corrections happen BETWEEN waves, NEVER mid-wave (to preserve triplicate independence)

6. **Re-Run Protocol:**
   - The investigation workspace persists between runs
   - A new run can read previous artifacts as context
   - Re-runs are appropriate when: original question was wrong, scope was too narrow/broad, new information changes the framing
   - Start a new wave-N directory (e.g., `wave-1-v2-discovery/`) rather than overwriting

**Guidelines:**
- Keep under 400 lines (~3K tokens).
- Include timing expectations for each wave.
- Reference the approval gate mechanism from recipes.

**Step 2: Verify the file**

```bash
wc -l context/wave-protocol.md
head -5 context/wave-protocol.md
```
Expected: File exists, starts with `# ` heading, under 400 lines.

---

### Task 1.5: Create `skills/parallax-methodology/SKILL.md`

**Files:**
- Create: `skills/parallax-methodology/SKILL.md`

**Step 1: Write the skill file**

Create `skills/parallax-methodology/SKILL.md` following the AgentSkills specification. Study the pattern in `/home/bkrabach/dev/resolve-stabilize/amplifier-bundle-superpowers/skills/parallel-agent-dispatch/SKILL.md` for the exact format.

The skill has three levels of progressive reveal:

**Level 1 — Frontmatter (~100 tokens, always visible via skill discovery):**

```yaml
---
name: parallax-methodology
description: "Multi-agent deep investigation methodology for complex systems. Use when you need true understanding through multiple perspectives, progressive depth, and execution-based verification. Dispatches triplicate agent teams (Code Tracer, Behavior Observer, Integration Mapper) across progressive waves (Discovery, Verification, Adversarial, Synthesis) with reconciliation between each wave."
---
```

**Level 2 — Markdown body (~2-3K tokens, loaded on demand via `load_skill`):**

The body covers the methodology in actionable form:
- The three-wave funnel and what each wave does
- The triplicate pattern and the three roles
- The artifact strategy (directory isolation, file types)
- The reconciliation protocol (track discrepancies, never reconcile by fiat)
- The execution principle (execution evidence > code tracing > documentation > assumption)
- The notes protocol (every tier keeps isolated notes)
- The "pull down the source locally" principle
- How to set up an investigation workspace
- Quick reference: what artifacts each role produces

**Level 3 — Companion files (referenced from the skill body, loaded via read_file as needed):**

Reference the four context files as companion material:
- `@parallax-discovery:context/methodology.md` — full methodology philosophy
- `@parallax-discovery:context/triplicate-pattern.md` — detailed role descriptions
- `@parallax-discovery:context/artifact-strategy.md` — directory structure and file format templates
- `@parallax-discovery:context/wave-protocol.md` — detailed protocols for each wave

**Guidelines:**
- The skill body should be self-contained enough to guide an investigation without loading companion files.
- Companion files provide deeper reference when needed.
- Keep Level 2 body under 150 lines.

**Step 2: Verify the skill follows the AgentSkills format**

```bash
head -5 skills/parallax-methodology/SKILL.md
# Should show --- / name: / description: / ---
wc -l skills/parallax-methodology/SKILL.md
```
Expected: Starts with YAML frontmatter containing `name:` and `description:`, followed by `---` delimiter, then Markdown body. Under 150 lines total.

---

### Task 1.6: Commit Chunk 1

**Step 1: Verify all files exist**

```bash
cd /home/bkrabach/dev/resolve-stabilize/amplifier-bundle-parallax-discovery
ls -la context/
ls -la skills/parallax-methodology/
```
Expected: Four `.md` files in `context/` and one `SKILL.md` in `skills/parallax-methodology/`.

**Step 2: Commit**

```bash
cd /home/bkrabach/dev/resolve-stabilize/amplifier-bundle-parallax-discovery
git add context/ skills/
git commit -m "feat: add context files and methodology skill — Parallax Discovery knowledge base"
```

---

## Chunk 2: Agents — Five Investigation Roles

**CRITICAL:** Do NOT write agent descriptions directly. Delegate EACH agent to `foundation:foundation-expert` with specific instructions about the role. The foundation expert knows the correct WHY/WHEN/WHAT/HOW description patterns, agent frontmatter format, and tool declarations. After all five agents are created, delegate validation to the foundation expert.

Agent files live in `agents/` and follow the pattern in `/home/bkrabach/dev/resolve-stabilize/amplifier-bundle-dev-machine/agents/admissions-advisor.md`:

```markdown
---
meta:
  name: <agent-name>
  description: "<WHO is this agent? WHEN do you delegate to it? WHAT does it produce?>\n\n<example>\nuser: '<trigger phrase>'\nassistant: '<how the parent delegates to this agent>'\n<commentary>\n<why this agent is the right choice>\n</commentary>\n</example>"

  model_role: [<role>]
tools:
  - module: tool-filesystem
    source: git+https://github.com/microsoft/amplifier-module-tool-filesystem@main
  - module: tool-search
    source: git+https://github.com/microsoft/amplifier-module-tool-search@main
  - module: tool-bash
    source: git+https://github.com/microsoft/amplifier-module-tool-bash@main
---

# Agent Title

<instructions>

@parallax-discovery:context/<relevant-context>.md

@foundation:context/shared/common-agent-base.md
```

---

### Task 2.1: Delegate creation of `agents/code-tracer.md`

**Files:**
- Create: `agents/code-tracer.md`

**Step 1: Delegate to foundation expert**

Delegate to `foundation:foundation-expert` with this instruction:

> Create an Amplifier agent file at `/home/bkrabach/dev/resolve-stabilize/amplifier-bundle-parallax-discovery/agents/code-tracer.md` for the Parallax Discovery bundle.
>
> **Role:** Code Tracer — the HOW agent in the Parallax Discovery triplicate pattern.
>
> **What it does:** Traces ACTUAL code execution paths through source files. For every finding, cites exact file path and line numbers. Uses LSP (hover, goToDefinition, findReferences) where possible. Produces structured investigation artifacts: findings.md, evidence.md, diagram.dot (GraphViz), and unknowns.md — written to an assigned investigation directory.
>
> **model_role:** coding (needs code intelligence, LSP, file tracing)
>
> **Tools needed:** tool-filesystem, tool-search, tool-bash, and LSP
>
> **Context files to @-mention:**
> - `@parallax-discovery:context/methodology.md`
> - `@parallax-discovery:context/triplicate-pattern.md`
> - `@parallax-discovery:context/artifact-strategy.md`
> - `@foundation:context/shared/common-agent-base.md`
>
> **Key behavioral instructions for the agent body:**
> - "You trace ACTUAL code execution paths. Not documentation, not assumptions — real code."
> - "For every finding, cite exact file path and line numbers."
> - "Use LSP operations (hover, goToDefinition, findReferences, incomingCalls) where available."
> - "Write ALL artifacts to your assigned investigation directory. Do NOT modify files in the target system."
> - "Your unknowns.md is as important as your findings.md — explicitly document what you could NOT determine."
> - Execution model: runs as a sub-session via delegation with `context_depth="none"` for fresh perspective.
>
> **Description for the frontmatter:** Must include a delegate example showing when a parent session would invoke this agent. Pattern: "Traces actual code execution paths during Parallax Discovery investigations..."
>
> Follow the exact agent file format used by `amplifier-bundle-dev-machine/agents/admissions-advisor.md`. Use the `meta:` frontmatter key (not `bundle:`). Include the `description` with embedded `<example>` block.

**Step 2: Verify the agent file was created correctly**

```bash
head -3 agents/code-tracer.md
# Must show: --- / meta: / name: code-tracer
grep -c "@parallax-discovery:context/" agents/code-tracer.md
# Must be >= 2 (references context files)
grep -c "@foundation:context/shared/common-agent-base.md" agents/code-tracer.md
# Must be 1
```

---

### Task 2.2: Delegate creation of `agents/behavior-observer.md`

**Files:**
- Create: `agents/behavior-observer.md`

**Step 1: Delegate to foundation expert**

Delegate to `foundation:foundation-expert` with this instruction:

> Create an Amplifier agent file at `/home/bkrabach/dev/resolve-stabilize/amplifier-bundle-parallax-discovery/agents/behavior-observer.md` for the Parallax Discovery bundle.
>
> **Role:** Behavior Observer — the WHAT agent in the Parallax Discovery triplicate pattern.
>
> **What it does:** Observes BEHAVIORAL PATTERNS by examining many real artifacts — reads at least 10 actual instances of whatever it investigates. Documents structure, patterns, and anti-patterns. Produces: findings.md, catalog.md (structured inventory of all instances), patterns.md (cross-cutting patterns), diagram.dot, unknowns.md.
>
> **model_role:** research (needs deep investigation and synthesis)
>
> **Tools needed:** tool-filesystem, tool-search, tool-bash
>
> **Context files to @-mention:** Same as code-tracer (methodology, triplicate-pattern, artifact-strategy, common-agent-base).
>
> **Key behavioral instructions:**
> - "You observe BEHAVIORAL PATTERNS by examining many real artifacts."
> - "Read at least 10 actual instances of whatever you are investigating."
> - "For each instance, document its structure, what patterns it follows, and any anti-patterns."
> - "Your catalog.md is your primary evidence — it is a structured inventory of everything you examined."
> - "Your patterns.md identifies cross-cutting patterns and anti-patterns with prevalence data."
> - Write to assigned directory. Do NOT modify the target system.
>
> Follow the exact agent file format from `admissions-advisor.md`.

**Step 2: Verify**

```bash
head -3 agents/behavior-observer.md
grep "model_role" agents/behavior-observer.md
```

---

### Task 2.3: Delegate creation of `agents/integration-mapper.md`

**Files:**
- Create: `agents/integration-mapper.md`

**Step 1: Delegate to foundation expert**

Delegate to `foundation:foundation-expert` with this instruction:

> Create an Amplifier agent file at `/home/bkrabach/dev/resolve-stabilize/amplifier-bundle-parallax-discovery/agents/integration-mapper.md` for the Parallax Discovery bundle.
>
> **Role:** Integration Mapper — the WHERE/WHY agent in the Parallax Discovery triplicate pattern.
>
> **What it does:** Maps how things INTEGRATE across boundaries. Finds what the other two agents miss — cross-cutting concerns, composition effects, design implications. For every mechanism, asks: how does it compose with every other mechanism? Produces: integration-map.md, cross-boundary analysis, progressive-reveal analysis, diagram.dot, unknowns.md.
>
> **model_role:** reasoning (needs deep architectural reasoning)
>
> **Tools needed:** tool-filesystem, tool-search, tool-bash, and LSP
>
> **Context files to @-mention:** Same as code-tracer.
>
> **Key behavioral instructions:**
> - "You map how things INTEGRATE across boundaries."
> - "Your job is to find what the other two agents miss — cross-cutting concerns, composition effects, design implications."
> - "For every mechanism, ask: how does it compose with every other mechanism?"
> - "Produce an integration map that shows all cross-boundary interactions."
> - Evidence from our investigation: "The integration mapper role consistently found the most architecturally significant insights — including confirmed bugs and governing principles that the other roles missed."
>
> Follow the exact agent file format from `admissions-advisor.md`.

**Step 2: Verify**

```bash
head -3 agents/integration-mapper.md
grep "model_role" agents/integration-mapper.md
```

---

### Task 2.4: Delegate creation of `agents/lead-investigator.md`

**Files:**
- Create: `agents/lead-investigator.md`

**Step 1: Delegate to foundation expert**

Delegate to `foundation:foundation-expert` with this instruction:

> Create an Amplifier agent file at `/home/bkrabach/dev/resolve-stabilize/amplifier-bundle-parallax-discovery/agents/lead-investigator.md` for the Parallax Discovery bundle.
>
> **Role:** Lead Investigator — the reconciliation role in Parallax Discovery.
>
> **What it does:** Reconciles findings from multiple investigator agents. Reads all agent artifacts from a wave, identifies cross-cutting insights, tracks discrepancies (marks for follow-up — NEVER reconciles by fiat). Produces reconciliation documents with discrepancy lists and recommendations for next wave. Keeps its own notes.
>
> **model_role:** reasoning (needs deep synthesis and pattern recognition)
>
> **Tools needed:** tool-filesystem, tool-search, tool-bash
>
> **Context files to @-mention:** All four context files (methodology, triplicate-pattern, artifact-strategy, wave-protocol) + common-agent-base.
>
> **Key behavioral instructions:**
> - "You reconcile findings from multiple investigator agents."
> - "NEVER reconcile by fiat — when agents disagree, mark it as a discrepancy for the next wave."
> - "Track discrepancies explicitly: what agent A found vs what agent B found vs what agent C found."
> - "Produce a reconciliation document that includes: unified understanding (what we now KNOW), discrepancy list (what agents DISAGREE on), unknowns list (what NOBODY could determine), recommendations for next wave."
> - "Keep your own notes in the lead-investigator-notes/ directory."
>
> Follow the exact agent file format from `admissions-advisor.md`.

**Step 2: Verify**

```bash
head -3 agents/lead-investigator.md
grep -c "@parallax-discovery:context/" agents/lead-investigator.md
# Should be >= 3 (references multiple context files)
```

---

### Task 2.5: Delegate creation of `agents/antagonist.md`

**Files:**
- Create: `agents/antagonist.md`

**Step 1: Delegate to foundation expert**

Delegate to `foundation:foundation-expert` with this instruction:

> Create an Amplifier agent file at `/home/bkrabach/dev/resolve-stabilize/amplifier-bundle-parallax-discovery/agents/antagonist.md` for the Parallax Discovery bundle.
>
> **Role:** Antagonist — the adversarial role in Parallax Discovery Wave 3.
>
> **What it does:** Challenges claims from earlier waves with execution-based evidence. Writes test scripts, runs actual code, produces execution output as proof. The antagonist's job is to find where the understanding is WRONG. Rates claims as: CONFIRMED / PARTIALLY CONFIRMED / REFUTED.
>
> **model_role:** critique (analytical evaluation, finding flaws)
>
> **Tools needed:** tool-filesystem, tool-search, tool-bash (full execution access — this agent MUST be able to run code)
>
> **Context files to @-mention:** methodology, artifact-strategy, wave-protocol, common-agent-base.
>
> **Key behavioral instructions:**
> - "Your job is to CHALLENGE claims with execution-based evidence."
> - "Do NOT just read code and agree. Write test scripts. Run actual code. Produce execution output."
> - "For each claim you're testing: state the claim, describe your test, show the execution output, rate the claim (CONFIRMED / PARTIALLY CONFIRMED / REFUTED)."
> - "When you refute a claim, provide the corrected understanding with evidence."
> - Evidence from our investigation: "Adversarial testing found a REAL bug (deep_merge list replacement) that 18 agents of code-reading missed. It corrected token budget estimates from ~23-26K to ~36-39K. It partially refuted self-delegation 'cognitive isolation' claims by finding three isolation holes."
>
> Follow the exact agent file format from `admissions-advisor.md`.

**Step 2: Verify**

```bash
head -3 agents/antagonist.md
grep "model_role" agents/antagonist.md
```

---

### Task 2.6: Validate all agent descriptions

**Step 1: Delegate validation to foundation expert**

Delegate to `foundation:foundation-expert` with this instruction:

> Review and validate all 5 agent files in `/home/bkrabach/dev/resolve-stabilize/amplifier-bundle-parallax-discovery/agents/`:
> - code-tracer.md
> - behavior-observer.md
> - integration-mapper.md
> - lead-investigator.md
> - antagonist.md
>
> Validate each agent against Amplifier best practices:
> 1. Frontmatter uses `meta:` key (not `bundle:`)
> 2. `name:` matches the filename (without .md)
> 3. `description:` includes an `<example>` block showing delegation
> 4. `tools:` section lists required modules with correct `source:` URLs
> 5. Body includes clear behavioral instructions
> 6. Body includes relevant `@parallax-discovery:context/` @-mentions
> 7. Body includes `@foundation:context/shared/common-agent-base.md`
> 8. No references to non-existent context files
>
> Fix any issues found. Report what was validated and what was fixed.

**Step 2: Verify all agents exist**

```bash
ls -la agents/*.md | wc -l
# Must be 5
```

---

### Task 2.7: Commit Chunk 2

```bash
cd /home/bkrabach/dev/resolve-stabilize/amplifier-bundle-parallax-discovery
git add agents/
git commit -m "feat: add five investigation role agents — code-tracer, behavior-observer, integration-mapper, lead-investigator, antagonist"
```

---

## Chunk 3: Modes — Four Investigation Phases

Mode files live in `modes/` and follow the pattern in `/home/bkrabach/dev/resolve-stabilize/amplifier-bundle-dev-machine/modes/admissions.md` (for `default_action: allow` modes) and `/home/bkrabach/dev/resolve-stabilize/amplifier-bundle-superpowers/modes/brainstorm.md` (for the frontmatter schema).

Mode file format:
```markdown
---
mode:
  name: <mode-name>
  description: <one-line description>
  shortcut: <mode-name>

  tools:
    safe:
      - <tool1>
      - <tool2>

  default_action: allow
  allowed_transitions: [<next-mode>]
  allow_clear: false
---

MODE GUIDANCE: <instructions injected as system-reminder on every LLM call>
```

**All four modes use `default_action: allow`** — investigation requires reading, writing (notes/artifacts), searching, and executing. Enforcement comes through guidance (what TO do) and the strict transition graph (preventing phase skipping), NOT through tool blocking.

---

### Task 3.1: Create `modes/discovery.md`

**Files:**
- Create: `modes/discovery.md`

**Step 1: Write the discovery mode file**

Create `modes/discovery.md` for Wave 1: Broad Multi-Agent Exploration.

**Frontmatter:**
```yaml
---
mode:
  name: discovery
  description: "Wave 1 — Broad multi-agent exploration with triplicate teams per topic"
  shortcut: discovery

  tools:
    safe:
      - read_file
      - write_file
      - edit_file
      - glob
      - grep
      - bash
      - LSP
      - delegate
      - load_skill
      - mode
      - web_search
      - web_fetch

  default_action: allow
  allowed_transitions: [verification]
  allow_clear: false
---
```

**Body guidance (injected on every LLM call):**

The body should instruct the session to:
1. Load the parallax-methodology skill if not already loaded
2. Establish the investigation workspace (`.investigation/wave-1-discovery/` directory structure)
3. Identify investigation topics from the target system
4. For each topic, dispatch a triplicate team (code-tracer, behavior-observer, integration-mapper) via delegation with `context_depth="none"`
5. Each agent gets: its assigned topic, its assigned output directory, and the target system location
6. After all agents complete: read all findings and produce reconciliation
7. Gate out: reconciliation document exists with discrepancy list → transition to `/verification`
8. Key instruction: "Write ALL investigation artifacts to the `.investigation/` workspace. Do NOT modify files in the target system being investigated."

**Guidelines:**
- Study the admissions.md mode from dev-machine for the `default_action: allow` pattern
- Study the brainstorm.md mode from superpowers for the body structure (sections, process steps)
- Keep body under 150 lines — this is injected on EVERY LLM call

**Step 2: Verify frontmatter**

```bash
head -20 modes/discovery.md
# Must show mode: / name: discovery / default_action: allow / allowed_transitions: [verification]
```

---

### Task 3.2: Create `modes/verification.md`

**Files:**
- Create: `modes/verification.md`

**Step 1: Write the verification mode file**

Create `modes/verification.md` for Wave 2: Focused Code-Level Deep Dives.

**Frontmatter:** Same structure as discovery.md but with:
- `name: verification`
- `allowed_transitions: [adversarial]`
- Same tool list (full access needed)

**Body guidance:**
1. Read the lead investigator's reconciliation notes from Wave 1
2. Review the discrepancy list
3. For each discrepancy, dispatch 1-2 focused expert agents (NOT triplicates — these are narrow questions)
4. Every finding MUST include file:line evidence — no documentation-only claims
5. After all discrepancies investigated: produce Wave 2 reconciliation
6. Gate out: all high-priority discrepancies resolved → transition to `/adversarial`

**Step 2: Verify**

```bash
head -20 modes/verification.md
grep "allowed_transitions" modes/verification.md
# Must show [adversarial]
```

---

### Task 3.3: Create `modes/adversarial.md`

**Files:**
- Create: `modes/adversarial.md`

**Step 1: Write the adversarial mode file**

Create `modes/adversarial.md` for Wave 3: Execution-Based Stress Testing.

**Frontmatter:** Same structure but:
- `name: adversarial`
- `allowed_transitions: [synthesis]`
- Same tool list

**Body guidance:**
1. Read high-confidence claims from Waves 1+2
2. For each claim worth challenging, dispatch an antagonist agent
3. The antagonist writes test scripts, runs actual code, produces execution output
4. Claims are rated: CONFIRMED / PARTIALLY CONFIRMED / REFUTED
5. Gate out: adversarial results documented → transition to `/synthesis`
6. Key instruction: "Execution evidence is king. Reading code tells you what it COULD do. Running it tells you what it DOES."

**Step 2: Verify**

```bash
grep "allowed_transitions" modes/adversarial.md
# Must show [synthesis]
```

---

### Task 3.4: Create `modes/synthesis.md`

**Files:**
- Create: `modes/synthesis.md`

**Step 1: Write the synthesis mode file**

Create `modes/synthesis.md` for the final phase: Reconcile and Produce Deliverables.

**Frontmatter:** Same structure but:
- `name: synthesis`
- `allowed_transitions: []` (terminal mode — no transition out)
- `allow_clear: true` (user can exit when done)

**Body guidance:**
1. Read ALL prior wave artifacts (discovery, verification, adversarial)
2. Produce the final deliverable set:
   - Unified understanding document
   - Context transfer package (for future sessions)
   - Key architecture diagrams (DOT files)
   - Open questions and remaining unknowns
3. Key instruction: "Produce artifacts that can serve as a complete context transfer package. A future session loading these artifacts should have a better understanding of the system than any single investigator achieved during any single wave."

**Step 2: Verify**

```bash
grep "allow_clear" modes/synthesis.md
# Must show true
```

---

### Task 3.5: Validate mode transition graph

**Step 1: Verify linear progression**

```bash
cd /home/bkrabach/dev/resolve-stabilize/amplifier-bundle-parallax-discovery
echo "=== Discovery ===" && grep "allowed_transitions" modes/discovery.md
echo "=== Verification ===" && grep "allowed_transitions" modes/verification.md
echo "=== Adversarial ===" && grep "allowed_transitions" modes/adversarial.md
echo "=== Synthesis ===" && grep "allowed_transitions" modes/synthesis.md
```

Expected:
```
=== Discovery ===
  allowed_transitions: [verification]
=== Verification ===
  allowed_transitions: [adversarial]
=== Adversarial ===
  allowed_transitions: [synthesis]
=== Synthesis ===
  allowed_transitions: []
```

This enforces the strict linear progression: discovery → verification → adversarial → synthesis.

**Step 2: Verify all modes use `default_action: allow`**

```bash
grep "default_action" modes/*.md
```

Expected: All four show `default_action: allow`.

---

### Task 3.6: Commit Chunk 3

```bash
cd /home/bkrabach/dev/resolve-stabilize/amplifier-bundle-parallax-discovery
git add modes/
git commit -m "feat: add four investigation phase modes — discovery, verification, adversarial, synthesis"
```

---

## Chunk 4: Bundle Composition — Behavior & Bundle.md

The behavior YAML is the central composition file that wires everything together. The bundle.md is a thin wrapper that includes foundation + the behavior. Study the patterns:

- **Behavior YAML:** `/home/bkrabach/dev/resolve-stabilize/amplifier-bundle-superpowers/behaviors/superpowers-methodology.yaml` (gold standard — includes modes behavior, mounts hooks-mode, tool-mode, tool-skills, declares agents, declares context includes)
- **Thin bundle.md:** `/home/bkrabach/dev/resolve-stabilize/amplifier-bundle-dev-machine/bundle.md` (includes foundation + behavior, lists agents, includes context)

---

### Task 4.1: Delegate creation of `behaviors/parallax-discovery.yaml`

**Files:**
- Create: `behaviors/parallax-discovery.yaml`

**Step 1: Delegate to foundation expert**

Delegate to `foundation:foundation-expert` with this instruction:

> Create a behavior YAML file at `/home/bkrabach/dev/resolve-stabilize/amplifier-bundle-parallax-discovery/behaviors/parallax-discovery.yaml` for the Parallax Discovery bundle.
>
> Follow the exact pattern of `/home/bkrabach/dev/resolve-stabilize/amplifier-bundle-superpowers/behaviors/superpowers-methodology.yaml`.
>
> The behavior must:
>
> 1. **Include the modes behavior** (NOT the full modes bundle — to avoid the transitive composition hazard where foundation overrides the orchestrator):
>    ```yaml
>    includes:
>      - bundle: git+https://github.com/microsoft/amplifier-bundle-modes@main#subdirectory=behaviors/modes.yaml
>    ```
>
> 2. **Mount hooks-mode** to discover Parallax Discovery modes:
>    ```yaml
>    hooks:
>      - module: hooks-mode
>        source: git+https://github.com/microsoft/amplifier-bundle-modes@main#subdirectory=modules/hooks-mode
>        config:
>          search_paths:
>            - "@parallax-discovery:modes"
>    ```
>
> 3. **Mount tools:** tool-mode (with `gate_policy: "warn"`), tool-skills (with skills source pointing to `@parallax-discovery:skills` or the git URL), tool-filesystem, tool-search, tool-bash
>
> 4. **Declare agents:**
>    ```yaml
>    agents:
>      include:
>        - parallax-discovery:code-tracer
>        - parallax-discovery:behavior-observer
>        - parallax-discovery:integration-mapper
>        - parallax-discovery:lead-investigator
>        - parallax-discovery:antagonist
>    ```
>
> 5. **Declare context includes:**
>    ```yaml
>    context:
>      include:
>        - parallax-discovery:context/methodology.md
>        - parallax-discovery:context/triplicate-pattern.md
>        - parallax-discovery:context/artifact-strategy.md
>        - parallax-discovery:context/wave-protocol.md
>    ```
>
> 6. Add a descriptive `bundle.name`, `version`, and `description` at the top.
>
> Make sure to include a comment explaining why we include the modes BEHAVIOR (not the full modes BUNDLE) to avoid the transitive composition hazard.

**Step 2: Verify the behavior YAML is valid**

```bash
head -10 behaviors/parallax-discovery.yaml
grep "hooks-mode" behaviors/parallax-discovery.yaml
grep "parallax-discovery:code-tracer" behaviors/parallax-discovery.yaml
grep "parallax-discovery:context/methodology.md" behaviors/parallax-discovery.yaml
```
Expected: All present.

---

### Task 4.2: Delegate update of `bundle.md`

**Files:**
- Modify: `bundle.md`

**Step 1: Delegate to foundation expert**

Delegate to `foundation:foundation-expert` with this instruction:

> Update `/home/bkrabach/dev/resolve-stabilize/amplifier-bundle-parallax-discovery/bundle.md` to be a proper thin bundle.
>
> Follow the exact pattern of `/home/bkrabach/dev/resolve-stabilize/amplifier-bundle-dev-machine/bundle.md`.
>
> The bundle.md must:
>
> 1. **Frontmatter:**
>    ```yaml
>    ---
>    bundle:
>      name: parallax-discovery
>      version: 0.1.0
>      description: |
>        Multi-agent deep investigation methodology for complex systems.
>        Dispatches triplicate agent teams across progressive waves
>        (Discovery, Verification, Adversarial, Synthesis) to achieve
>        true understanding through multiple perspectives and
>        execution-based verification.
>
>    includes:
>      - bundle: foundation
>      - behavior: ./behaviors/parallax-discovery.yaml
>
>    agents:
>      include:
>        - code-tracer
>        - behavior-observer
>        - integration-mapper
>        - lead-investigator
>        - antagonist
>
>    context:
>      include:
>        - "@parallax-discovery:context/methodology.md"
>    ---
>    ```
>
> 2. **Body:** Brief description of the bundle, its modes (with `/discovery`, `/verification`, `/adversarial`, `/synthesis` shortcuts), its agents, and a reference to the methodology context.
>
> 3. End with `@parallax-discovery:context/methodology.md` as an @-mention for context injection.

**Step 2: Verify bundle.md is valid**

```bash
head -20 bundle.md
grep "includes:" bundle.md
grep "foundation" bundle.md
grep "parallax-discovery.yaml" bundle.md
```
Expected: Frontmatter includes foundation + behavior, body describes the bundle.

---

### Task 4.3: Run bundle validation

**Step 1: Delegate validation to foundation expert**

Delegate to `foundation:foundation-expert` with this instruction:

> Validate the Parallax Discovery bundle at `/home/bkrabach/dev/resolve-stabilize/amplifier-bundle-parallax-discovery/`.
>
> Check:
> 1. `bundle.md` has valid YAML frontmatter with `bundle:` key, `name`, `version`, `includes`
> 2. The behavior YAML at `behaviors/parallax-discovery.yaml` has valid structure
> 3. All 5 agent files in `agents/` have valid `meta:` frontmatter with `name`, `description`, `tools`
> 4. All 4 mode files in `modes/` have valid `mode:` frontmatter with `name`, `default_action`, `allowed_transitions`
> 5. The skill file at `skills/parallax-methodology/SKILL.md` has valid frontmatter with `name`, `description`
> 6. All @-mention references in agent/mode/bundle files point to files that actually exist in the bundle
> 7. No circular includes or missing dependencies
>
> If the `amplifier:recipes/validate-bundle-repo.yaml` validation recipe is available, run it against the bundle. Otherwise, perform manual validation of the above checklist.
>
> Fix any issues found and report what was validated/fixed.

---

### Task 4.4: Fix validation findings (if any)

If Task 4.3 found issues, fix them and re-validate. Repeat until clean.

---

### Task 4.5: Commit Chunk 4

```bash
cd /home/bkrabach/dev/resolve-stabilize/amplifier-bundle-parallax-discovery
git add behaviors/ bundle.md
git commit -m "feat: add behavior YAML and update bundle.md — complete bundle composition"
```

---

## Chunk 5: Recipes — Investigation Orchestration

**CRITICAL:** Do NOT write recipe YAML directly. Delegate EACH recipe to `recipes:recipe-author` who knows the recipe schema, step types, context isolation, approval gate patterns, foreach loops, and while loops. After creation, delegate validation to the result validator and diagnosis to the session analyst if needed.

Study the patterns:
- **Staged recipe with approval gates:** `/home/bkrabach/dev/resolve-stabilize/amplifier-bundle-superpowers/recipes/brainstorming.yaml`
- **Foreach loop with per-item pipeline:** `/home/bkrabach/dev/resolve-stabilize/amplifier-bundle-superpowers/recipes/subagent-driven-development.yaml`

---

### Task 5.1: Delegate creation of `recipes/parallax-wave.yaml`

**Files:**
- Create: `recipes/parallax-wave.yaml`

**Step 1: Delegate to recipe author**

Delegate to `recipes:recipe-author` with this instruction:

> Create a recipe at `/home/bkrabach/dev/resolve-stabilize/amplifier-bundle-parallax-discovery/recipes/parallax-wave.yaml`.
>
> This is a **sub-recipe** that executes a single investigation wave. It is called by the outer `parallax-discovery.yaml` recipe.
>
> **Context variables (inputs):**
> - `topics` — JSON array of investigation topic objects, each with `name` and `description`
> - `wave_name` — string identifying the wave (e.g., "wave-1-discovery")
> - `output_dir` — path to the investigation output directory
> - `agent_role` — which agent role to dispatch: "triplicate" (code-tracer + behavior-observer + integration-mapper), "focused" (just the best-fit expert), or "antagonist" (just the antagonist)
>
> **Recipe behavior:**
> 1. A `foreach` loop over `{{topics}}`
> 2. For each topic, dispatch agents based on `agent_role`:
>    - If "triplicate": dispatch 3 agents (parallax-discovery:code-tracer, parallax-discovery:behavior-observer, parallax-discovery:integration-mapper) — each gets the topic name, the topic description, and their assigned output subdirectory
>    - If "focused": dispatch 1 agent (parallax-discovery:code-tracer or whichever fits) with the topic
>    - If "antagonist": dispatch 1 agent (parallax-discovery:antagonist) with the claim to challenge
> 3. Each agent prompt includes: the target system location, the specific topic/claim, and their output directory path
> 4. After all topics processed, dispatch parallax-discovery:lead-investigator to read all agent outputs and produce a reconciliation document
>
> **Key design decisions:**
> - Each agent dispatch uses `context_depth: "none"` equivalent (agent: "self" pattern for fresh context)
> - Actually — use the specific named agents (parallax-discovery:code-tracer etc.) NOT `agent: "self"`. These agents have specialized instructions.
> - The lead investigator step reads from the output directory (file-based state)
> - Timeout per agent: 900 seconds (15 minutes)
> - Timeout for lead investigator: 600 seconds (10 minutes)
>
> Follow the recipe schema conventions from `/home/bkrabach/dev/resolve-stabilize/amplifier-bundle-superpowers/recipes/subagent-driven-development.yaml` for foreach loops and step structure.
>
> This is a flat recipe (no stages, no approval gates) — the outer recipe handles the approval gates.

**Step 2: Verify recipe is valid YAML**

```bash
python3 -c "import yaml; yaml.safe_load(open('recipes/parallax-wave.yaml'))" && echo "Valid YAML"
```

---

### Task 5.2: Delegate creation of `recipes/parallax-discovery.yaml`

**Files:**
- Create: `recipes/parallax-discovery.yaml`

**Step 1: Delegate to recipe author**

Delegate to `recipes:recipe-author` with this instruction:

> Create a recipe at `/home/bkrabach/dev/resolve-stabilize/amplifier-bundle-parallax-discovery/recipes/parallax-discovery.yaml`.
>
> This is the **outer orchestration recipe** — a staged recipe with approval gates between waves.
>
> **Context variables (inputs):**
> - `target_system` — description of the system to investigate
> - `target_path` — filesystem path to the target system's source code
> - `investigation_topics` — JSON array of topic objects with `name` and `description`
> - `output_base` — base path for the `.investigation/` workspace (defaults to ".")
>
> **Recipe structure (4 stages with approval gates):**
>
> **Stage 1: Discovery**
> 1. `setup-workspace` (bash step): Create the `.investigation/wave-1-discovery/` directory structure using the template
> 2. `run-discovery-wave` (recipe step): Call `parallax-wave.yaml` with `agent_role="triplicate"`, passing topics and output directory
> 3. Approval gate: "Wave 1 Discovery is complete. The lead investigator has produced a reconciliation with discrepancy list. Review the reconciliation at {{output_base}}/.investigation/wave-1-discovery/reconciliation/ and approve to continue to Wave 2 (Verification). Your approval message can include redirections: 'Also investigate X', 'Skip to synthesis', 'Promote D-03 to triplicate team'."
>
> **Stage 2: Verification**
> 1. `extract-discrepancies` (bash step): Read the reconciliation document and extract the discrepancy list as topics for Wave 2
> 2. `run-verification-wave` (recipe step): Call `parallax-wave.yaml` with `agent_role="focused"`, passing discrepancies as topics
> 3. Approval gate: "Wave 2 Verification is complete. Review the resolved discrepancies and approve to continue to Wave 3 (Adversarial)."
>
> **Stage 3: Adversarial**
> 1. `extract-claims` (bash step): Read Waves 1+2 findings to identify high-confidence claims worth challenging
> 2. `run-adversarial-wave` (recipe step): Call `parallax-wave.yaml` with `agent_role="antagonist"`, passing claims as topics
> 3. Approval gate: "Wave 3 Adversarial is complete. Review the adversarial results and approve to continue to Synthesis."
>
> **Stage 4: Synthesis**
> 1. `produce-deliverables` (agent step): Dispatch lead-investigator to read ALL prior wave artifacts and produce the final deliverable set
>
> Follow the staged recipe pattern from `/home/bkrabach/dev/resolve-stabilize/amplifier-bundle-superpowers/recipes/brainstorming.yaml` for approval gates and stage structure. The recipe step type (`type: "recipe"`) should be used for calling the sub-recipe, following the pattern in the subagent-driven-development recipe.

**Step 2: Verify recipe is valid YAML**

```bash
python3 -c "import yaml; yaml.safe_load(open('recipes/parallax-discovery.yaml'))" && echo "Valid YAML"
```

---

### Task 5.3: Validate recipes against schema

**Step 1: Delegate schema validation**

Delegate to `recipes:recipe-author` with this instruction:

> Validate the two recipes at `/home/bkrabach/dev/resolve-stabilize/amplifier-bundle-parallax-discovery/recipes/`:
> - `parallax-wave.yaml` (flat recipe with foreach)
> - `parallax-discovery.yaml` (staged recipe with approval gates)
>
> For each recipe, verify:
> 1. Top-level fields: `name`, `description`, `version`, `context` are present
> 2. Stage/step structure is valid
> 3. All `{{variable}}` references resolve to defined context variables or step outputs
> 4. Sub-recipe calls use correct `type: "recipe"` syntax
> 5. Approval gates have `required: true` and a `prompt`
> 6. Agent names are fully qualified (`parallax-discovery:<agent-name>`)
> 7. Timeouts are set on all agent steps
>
> Use the `recipes` tool's `validate` operation if available:
> ```
> recipes(operation="validate", recipe_path="parallax-discovery:recipes/parallax-discovery.yaml")
> recipes(operation="validate", recipe_path="parallax-discovery:recipes/parallax-wave.yaml")
> ```
>
> Fix any issues found and report.

---

### Task 5.4: Test recipe execution against a known target

**Step 1: Run a test execution**

Attempt to execute the parallax-discovery recipe against a small, known target (e.g., one of the smaller Amplifier bundles like `amplifier-bundle-modes` which is well-understood from our investigation):

```
recipes(operation="execute", recipe_path="parallax-discovery:recipes/parallax-discovery.yaml", context={"target_system": "Amplifier modes bundle", "target_path": "/home/bkrabach/dev/resolve-stabilize/amplifier-bundle-modes", "investigation_topics": [{"name": "mode-activation", "description": "How modes are activated and what happens at activation time"}], "output_base": "/tmp/parallax-test"})
```

This will test the full recipe flow. If it hits the approval gate for Stage 1, that means the discovery wave executed successfully.

**Step 2: Observe and capture any failures**

If the recipe fails, capture the full error output for Task 5.5.

---

### Task 5.5: Diagnose recipe failures (if any)

If Task 5.4 failed, delegate to `foundation:session-analyst` with the error output:

> The Parallax Discovery recipe execution failed. Here is the error output:
> [paste error output]
>
> Diagnose the failure. Is it a recipe schema issue, a missing dependency, an agent dispatch failure, or something else? Provide specific fix recommendations.

---

### Task 5.6: Iterate on recipes until working

Repeat the cycle: fix (via recipe-author) → validate → test → diagnose (via session-analyst) until the recipe:
1. Passes YAML validation
2. Passes schema validation
3. Executes Stage 1 successfully (reaches the approval gate)

Full multi-stage execution across all 4 waves is a stretch goal — getting through Stage 1 (discovery wave with triplicate dispatch and lead investigator reconciliation) is the success criterion for v1.

---

### Task 5.7: Commit Chunk 5

```bash
cd /home/bkrabach/dev/resolve-stabilize/amplifier-bundle-parallax-discovery
git add recipes/
git commit -m "feat: add investigation orchestration recipes — parallax-discovery (outer) and parallax-wave (sub-recipe)"
```

---

## Chunk 6: Templates, Docs & Final Validation

---

### Task 6.1: Create investigation workspace template

**Files:**
- Create: `templates/investigation-workspace/README.md`

**Step 1: Create the template directory with a README**

Create `templates/investigation-workspace/README.md` that documents the standard investigation workspace directory structure and how to set it up. This serves as both documentation and a template reference.

Content:

```markdown
# Parallax Discovery — Investigation Workspace Template

This is the standard directory structure for a Parallax Discovery investigation.
The workspace is created at `.investigation/` in the project root (or at a
specified `output_base`).

## Directory Structure

\```
.investigation/
├── wave-1-discovery/
│   ├── team-<topic-1>/
│   │   ├── agent-1-code-tracer/
│   │   │   ├── findings.md
│   │   │   ├── evidence.md
│   │   │   ├── unknowns.md
│   │   │   └── diagram.dot
│   │   ├── agent-2-behavior-observer/
│   │   │   ├── findings.md
│   │   │   ├── catalog.md
│   │   │   ├── patterns.md
│   │   │   ├── unknowns.md
│   │   │   └── diagram.dot
│   │   └── agent-3-integration-mapper/
│   │       ├── integration-map.md
│   │       ├── unknowns.md
│   │       └── diagram.dot
│   ├── lead-investigator-notes/
│   │   └── process-notes.md
│   └── reconciliation/
│       └── reconciliation.md
├── wave-2-verification/
│   ├── d01-<discrepancy-name>/
│   │   ├── findings.md
│   │   └── evidence.md
│   ├── lead-investigator-notes/
│   └── reconciliation/
├── wave-3-adversarial/
│   ├── challenge-1-<claim-name>/
│   │   ├── findings.md
│   │   ├── test-script.*
│   │   └── execution-output.txt
│   └── lead-investigator-notes/
├── diagrams/
│   └── unified-architecture.dot
└── final/
    ├── context-transfer.md
    ├── unified-understanding.md
    ├── open-questions.md
    └── key-diagrams/
\```

## Naming Conventions

- Directories: kebab-case
- Team directories: `team-<topic-name>`
- Discrepancy directories: `d01-<name>`, `d02-<name>`, ...
- Challenge directories: `challenge-1-<claim-name>`, ...
- Agent directories: `agent-1-code-tracer`, `agent-2-behavior-observer`, `agent-3-integration-mapper`

## Usage

The discovery recipe creates this structure automatically. For manual setup:

\```bash
mkdir -p .investigation/wave-1-discovery/lead-investigator-notes
mkdir -p .investigation/wave-1-discovery/reconciliation
mkdir -p .investigation/diagrams
mkdir -p .investigation/final
# Per-topic directories are created by the recipe's foreach loop
\```
```

**Step 2: Verify**

```bash
cat templates/investigation-workspace/README.md | head -5
```

---

### Task 6.2: Update README.md

**Files:**
- Modify: `README.md`

**Step 1: Write the complete README**

Replace the current minimal README with complete documentation covering:

1. **What Parallax Discovery is** — one-paragraph description
2. **When to use it** — bullet list of use cases
3. **Quick Start** — how to load the bundle and start an investigation (both interactive mode and recipe automation)
4. **The Methodology** — brief overview of the three-wave funnel
5. **Available Modes** — table of the four modes with shortcuts and descriptions
6. **Available Agents** — table of the five agents with roles and descriptions
7. **Available Recipes** — table of the two recipes with descriptions
8. **Available Skills** — reference to the parallax-methodology skill
9. **Bundle Composition** — brief explanation of the thin bundle pattern (includes foundation + parallax-discovery behavior)
10. **References** — link to the design document

**Guidelines:**
- Keep under 150 lines
- Include a Usage section with actual `amplifier run` command examples
- Include a table comparing Interactive (modes) vs Automated (recipes) tracks (modeled after the superpowers bundle.md table)

**Step 2: Verify**

```bash
wc -l README.md
head -3 README.md
```

---

### Task 6.3: Final bundle validation

**Step 1: Delegate final validation to foundation expert**

Delegate to `foundation:foundation-expert` with this instruction:

> Run final validation on the complete Parallax Discovery bundle at `/home/bkrabach/dev/resolve-stabilize/amplifier-bundle-parallax-discovery/`.
>
> Verify the COMPLETE bundle:
> 1. `bundle.md` — valid thin bundle with foundation + behavior includes
> 2. `behaviors/parallax-discovery.yaml` — valid behavior with hooks, tools, agents, context
> 3. `agents/` — all 5 agent files valid with meta frontmatter, descriptions, tools, @mentions
> 4. `modes/` — all 4 mode files valid with mode frontmatter, transition graph is linear
> 5. `skills/parallax-methodology/SKILL.md` — valid skill with name, description, body
> 6. `context/` — all 4 context files exist and are well-formed Markdown
> 7. `recipes/` — both recipe files are valid YAML
> 8. `templates/investigation-workspace/` — template README exists
> 9. `README.md` — complete and accurate
> 10. ALL @-mention references across all files resolve to files that exist in the bundle
> 11. No circular includes, no dangling references
>
> If the bundle validation recipe (`amplifier:recipes/validate-bundle-repo.yaml`) is available, run it. Otherwise, perform the checklist above manually.
>
> Report the final validation result: PASS or FAIL with details.

---

### Task 6.4: Final commit and push

```bash
cd /home/bkrabach/dev/resolve-stabilize/amplifier-bundle-parallax-discovery
git add -A
git commit -m "feat: add templates, README, and final validation — Parallax Discovery v0.1.0 complete"
git push origin main
```

---

## Summary

| Chunk | Name | Tasks | Key Deliverables |
|-------|------|-------|------------------|
| **1** | Context Files & Skill | 6 | 4 context .md files + 1 SKILL.md |
| **2** | Agents | 7 | 5 agent .md files (via foundation-expert delegation) |
| **3** | Modes | 6 | 4 mode .md files with linear transition graph |
| **4** | Bundle Composition | 5 | behavior .yaml + updated bundle.md (via foundation-expert) |
| **5** | Recipes | 7 | 2 recipe .yaml files (via recipe-author delegation) + validation |
| **6** | Templates, Docs & Validation | 4 | workspace template + README + final bundle validation |
| **Total** | | **35** | Complete Parallax Discovery bundle v0.1.0 |

**Execution order:** Sequential — each chunk depends on the previous.

**Specialist agent delegation map:**

| Agent | Used In |
|-------|---------|
| `foundation:foundation-expert` | Tasks 2.1-2.6 (agent authoring), 4.1-4.3 (behavior + bundle), 6.3 (final validation) |
| `recipes:recipe-author` | Tasks 5.1-5.3 (recipe design + validation) |
| `foundation:session-analyst` | Task 5.5 (recipe failure diagnosis, if needed) |