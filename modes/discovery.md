---
mode:
  name: discovery
  description: "Wave 1 — broad multi-agent exploration with triplicate teams investigating from independent perspectives"
  shortcut: discovery

  default_action: allow
  allowed_transitions: [verification]
  gate_policy: warn
  allow_clear: false
---

DISCOVERY MODE activated. You are conducting Wave 1 of a Parallax Discovery investigation — broad, multi-perspective exploration.

## On Entry

Load the parallax-methodology skill for full methodology reference:

```
load_skill(skill_name="parallax-methodology")
```

Read `@parallax-discovery:context/wave-protocol.md` and `@parallax-discovery:context/artifact-strategy.md` for detailed protocols.

## Establish the Investigation Workspace

Create the `.investigation/` directory structure before dispatching any agents:

```
.investigation/
├── wave-1/
│   ├── {team-name}/
│   │   ├── agent-1-code-tracer/
│   │   ├── agent-2-behavior-observer/
│   │   └── agent-3-integration-mapper/
│   └── foreman-notes/
├── wave-2/
├── wave-3/
└── final/
```

Clone or submodule all target repositories locally into the workspace. You cannot deeply investigate what you do not have local filesystem access to. Agents need local source for LSP navigation and file:line citations.

## Dispatch Triplicate Agent Teams

For each investigation topic, dispatch three agents with distinct roles:

- **Code Tracer** (`parallax-discovery:code-tracer`) — traces HOW things work in the code. Uses LSP, cites file:line.
- **Behavior Observer** (`parallax-discovery:behavior-observer`) — catalogs WHAT things look like in practice. Examines 10+ real instances.
- **Integration Mapper** (`parallax-discovery:integration-mapper`) — maps WHERE things connect and WHY it matters. Looks at cross-boundary composition.

Each agent MUST be dispatched with `context_depth="none"` for genuine independence — no shared assumptions, no inherited biases. Each agent writes to its own isolated directory. No agent reads another agent's output.

## DOT Diagrams as Discovery Tools

Every agent should produce a `diagram.dot` file. DOT diagrams are discovery tools, not just documentation — forcing findings into a visual representation reveals missing connections, circular dependencies, and components mentioned in prose but not actually connected to anything.

## Lead Investigator Reconciliation

After all agent teams have written their artifacts, dispatch the lead investigator (`parallax-discovery:lead-investigator`) to:

1. Read ALL artifacts from every agent in every team
2. Identify cross-cutting insights and discrepancies between agents
3. Write reconciliation notes to `foreman-notes/reconciliation.md`
4. Track each discrepancy with an ID (D-01, D-02, etc.) and priority rating

The lead investigator does NOT reconcile by fiat — discrepancies are marked for investigation, never resolved by picking the "more plausible" answer.

<CRITICAL>
Do NOT modify any files in the target system being investigated. This is a read-only investigation. All artifacts are written to the `.investigation/` workspace only.
</CRITICAL>

## Gate: Transitioning to /verification

Before transitioning to `/verification`, ensure ALL of the following:

1. **Investigation workspace exists** with the standard `.investigation/` directory structure
2. **All dispatched agent teams have written findings** — each agent's directory contains its expected artifact set (findings.md, evidence.md, diagram.dot, unknowns.md, plus role-specific files)
3. **Lead investigator has written reconciliation notes** in `foreman-notes/reconciliation.md` with identified discrepancies, priority ratings, and recommendations for Wave 2

If any of these conditions are not met, do not transition. Complete the missing work first.

```
mode(operation="set", name="verification")
```
---

@parallax-discovery:context/methodology.md
