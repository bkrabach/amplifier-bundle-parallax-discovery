# Artifact Strategy

## Directory Isolation Per Agent

Every investigator agent writes to its own isolated subdirectory within the investigation workspace. This is non-negotiable for two reasons:

1. **No conflicts.** Multiple agents running concurrently cannot overwrite each other's work. Each agent's `findings.md` is in its own directory.
2. **Independent perspectives.** When the lead investigator reads artifacts, each agent's complete analysis is self-contained. The directory boundary makes it impossible for agents to accidentally harmonize their findings.

### Directory Structure Template

```
.investigation/
├── wave-1/
│   ├── {team-name}/
│   │   ├── {agent-1-role}/
│   │   │   ├── findings.md
│   │   │   ├── evidence.md
│   │   │   ├── diagram.dot
│   │   │   └── unknowns.md
│   │   ├── {agent-2-role}/
│   │   │   ├── findings.md
│   │   │   ├── catalog.md
│   │   │   ├── patterns.md
│   │   │   ├── diagram.dot
│   │   │   └── unknowns.md
│   │   └── {agent-3-role}/
│   │       ├── integration-map.md
│   │       ├── diagram.dot
│   │       └── unknowns.md
│   └── foreman-notes/
│       └── reconciliation.md
├── wave-2/
│   ├── {discrepancy-id}/
│   │   ├── findings.md
│   │   └── evidence.md
│   └── foreman-notes/
│       └── reconciliation.md
├── wave-3/
│   ├── {challenge-id}/
│   │   ├── findings.md
│   │   ├── test-scripts/
│   │   └── execution-output/
│   └── foreman-notes/
│       └── reconciliation.md
└── final/
    └── (synthesis deliverables)
```

### Naming Conventions

- **Team directories:** Descriptive name reflecting the investigation topic (e.g., `team-alpha`, `hooks-mechanism`, `recipe-engine`)
- **Agent directories:** Role plus context (e.g., `agent-1-code-tracer`, `agent-2-behavior-observer`, `agent-3-integration-mapper`)
- **Discrepancy directories:** ID from reconciliation (e.g., `d01-mode-agent-linkage`, `d04-deep-merge-lists`)
- **Challenge directories:** Descriptive name (e.g., `challenge-1-jsonl-event-sink`, `challenge-3-deep-merge-breakage`)

## File Types and Purposes

Each file type serves a distinct purpose. Splitting by type enables on-demand loading — a reader can grab just the evidence file without loading the full narrative, or just the unknowns to plan the next wave.

### findings.md — Main Analysis

The primary narrative document. Contains the agent's analysis, conclusions, and reasoning. Written in prose with headers organizing by topic. This is what the lead investigator reads first.

### unknowns.md — What Couldn't Be Determined

Equally important as findings. Every agent explicitly documents:
- What it tried to find but couldn't
- What it suspects but can't confirm
- What would require different tools or access to determine
- What questions its findings raise but don't answer

Unknowns from Wave 1 directly feed Wave 2's investigation agenda. Asking agents to capture what they DON'T know is as valuable as what they DO know.

### evidence.md — File:Line Citations

Structured evidence supporting the findings. Every claim in findings.md should have a corresponding entry here with exact file paths and line numbers. Format:

```
### [Claim summary]
- `path/to/file.py:42-58` — [what this code shows]
- `other/file.rs:120` — [what this line proves]
```

Required in Wave 2 (verification). Strongly encouraged in Wave 1.

### diagram.dot — GraphViz Visualization

A DOT-format graph showing relationships, flows, or architecture. DOT diagrams serve as **discovery tools, not just documentation** — the act of forcing findings into a visual representation reveals:

- Missing connections the narrative glossed over
- Circular dependencies the prose didn't make obvious
- Components mentioned in findings but not connected to anything
- Discrepancies between what the agent described and what it actually mapped

In the foundational investigation, every agent produced a DOT diagram, and each revealed different structure. The diagrams are useful for AI participants too — they force structured thinking about relationships.

### catalog.md — Structured Inventory

Used by Behavior Observers. A structured listing of all instances examined: names, locations, sizes, types, patterns. Enables quantitative claims ("58% of bundles use the thin pattern") rather than vague impressions.

### patterns.md — Cross-Cutting Patterns

Used by Behavior Observers. Patterns and anti-patterns observed across multiple instances. Each pattern includes: where it was observed, how frequently, and what its implications are.

### integration-map.md — Cross-Boundary Analysis

Used by Integration Mappers. Maps how the investigated mechanism connects to other mechanisms. For every boundary: what crosses it, in which direction, and what gets lost or transformed.

## The Notes Protocol

Every tier in the investigation hierarchy keeps its own isolated notes:

- **Investigator agents** write findings, evidence, unknowns, and diagrams to their assigned directories
- **The lead investigator** writes reconciliation notes to the `foreman-notes/` directory
- **Nobody edits anyone else's files.** The lead investigator's reconciliation references agent findings but doesn't modify them.

This isolation ensures:
- Every agent's original perspective is preserved intact
- The reconciliation is a synthesis, not an edit
- Discrepancies remain visible — they're not silently smoothed away
- Any future reader can trace exactly which agent produced which finding

## The "Pull Down Source Locally" Principle

You cannot deeply investigate what you do not have local access to. Before starting an investigation:

1. Clone or submodule all target repositories into the investigation workspace
2. Ensure agents have filesystem access to the actual source code
3. Don't rely on cached bundles, installed packages, or documentation — get the source

Agents with local source can use LSP for precise navigation (goToDefinition, findReferences), trace actual code paths, and cite exact file:line evidence. Agents without local source produce documentation-level findings at best.

## Many Files Over One Big File

Split investigation artifacts by type rather than combining everything into one large document:

- **Narrative** (findings.md) — for reading and understanding
- **Visual** (diagram.dot) — for structural insight, renderable by GraphViz viewers
- **Evidence** (evidence.md) — for verification and audit
- **Inventory** (catalog.md, patterns.md) — for quantitative reference
- **Gaps** (unknowns.md) — for planning next steps
- **Synthesis** (reconciliation.md) — for cross-agent integration

This split enables:
- **On-demand loading** — load only what you need for the current task
- **Appropriate viewers** — DOT files render as graphs; Markdown renders as prose
- **Targeted updates** — add evidence without rewriting the narrative
- **Token management** — individual files stay within reasonable context sizes
- **Parallel consumption** — different readers can examine different aspects simultaneously
