# Investigation Workspace Template

This is the standard directory layout for a Parallax Discovery investigation.
Copy this template to your investigation root (or let the recipe create it
automatically) and populate it as the investigation proceeds.

## Directory Structure

```
investigation-workspace/
├── wave-1-discovery/
│   ├── team-A/                          # One team per investigation topic
│   │   ├── agent-1-code-tracer/         # HOW — traces execution paths
│   │   ├── agent-2-behavior-observer/   # WHAT — catalogs real instances
│   │   └── agent-3-integration-mapper/  # WHERE — maps cross-boundary connections
│   └── lead-investigator-notes/         # Reconciliation after all teams report
├── wave-2-verification/
│   └── lead-investigator-notes/         # Reconciliation after verification
├── wave-3-adversarial/
│   └── lead-investigator-notes/         # Reconciliation after adversarial testing
├── wave-4-synthesis/                    # Final deliverables
├── diagrams/                            # All DOT diagrams collected for easy access
└── final-artifacts/                     # The deliverable set from synthesis
```

## What Each Directory Is For

### wave-1-discovery/

Broad exploration with triplicate agent teams. The `team-A/` structure shown
here is a template — actual investigations create `team-A/`, `team-B/`,
`team-C/`, etc., one per investigation topic. Each team gets three agents
that investigate the same topic from different angles.

Each agent writes to its own isolated subdirectory. This isolation is
critical — agents must not read each other's output, so that their
perspectives remain genuinely independent.

The `lead-investigator-notes/` directory is where the lead investigator
writes the reconciliation document after reading all agent artifacts. The
lead investigator identifies cross-cutting insights, catalogs discrepancies
with IDs (D-01, D-02, ...), and recommends focus areas for Wave 2.

### wave-2-verification/

Focused deep dives on specific discrepancies and unknowns from Wave 1.
One expert agent per discrepancy, not triplicates — verification is
targeted, not exploratory. Every claim requires `file:line` citations.

The `lead-investigator-notes/` directory holds the reconciliation of
verification results — which discrepancies were resolved, which remain open.

### wave-3-adversarial/

Execution-based stress testing of the strongest claims. Antagonist agents
write test scripts, run actual code, and capture output as evidence.
They receive no prior findings and attempt to disprove claims.

The `lead-investigator-notes/` directory holds the reconciliation of
adversarial results — which claims were confirmed, refuted, or corrected.

### wave-4-synthesis/

Where the lead investigator produces the final deliverable set after all
waves are complete. Contains the unified understanding, consolidated
architecture diagram, open questions, and methodology notes.

### diagrams/

Collects all DOT diagrams from all waves for easy access. Each agent
produces its own `diagram.dot` in its artifact directory — this directory
provides a single place to find them all. DOT diagrams are discovery
tools: forcing findings into a visual representation reveals gaps and
contradictions that prose glosses over.

### final-artifacts/

The deliverable set from synthesis — the context transfer package. Any
future session loading these files gains the investigation's full
understanding without re-running the investigation. Typical contents:

- `unified-understanding.md` — What we know, with confidence levels
- `architecture-diagram.dot` — Consolidated system diagram
- `open-questions.md` — What remains unknown, prioritized
- `methodology-notes.md` — What worked and what didn't (meta-learning)
- `investigation-summary.md` — Executive summary (1-2 pages)