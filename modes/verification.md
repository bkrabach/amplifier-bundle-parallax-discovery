---
mode:
  name: verification
  description: "Wave 2 — focused code-level deep dives resolving discrepancies with file:line evidence"
  shortcut: verification

  default_action: allow
  allowed_transitions: [adversarial]
  gate_policy: warn
  allow_clear: false
---

VERIFICATION MODE activated. You are conducting Wave 2 of a Parallax Discovery investigation — focused deep dives on specific discrepancies and unknowns from Wave 1.

## Review the Reconciliation

Start by reading the lead investigator's Wave 1 reconciliation notes:

```
read_file(".investigation/wave-1/foreman-notes/reconciliation.md")
```

Identify all discrepancies (where agents disagreed) and unknowns (questions no agent could answer). Prioritize each:
- **HIGH** — affects design decisions or architectural understanding
- **MEDIUM** — important but not blocking
- **LOW** — nice to know

## Dispatch Focused Experts

For each high-priority discrepancy or unknown, dispatch one to two focused expert agents. Triplicates are typically NOT needed in Wave 2 — verification is targeted, not exploratory. Match the agent to the discrepancy type:

- Code-level discrepancies → code-tracing agents with LSP skills
- Behavioral questions → research-oriented agents
- Integration concerns → agents with cross-system awareness

Each expert writes findings and evidence to `.investigation/wave-2/{discrepancy-id}/`.

## Evidence Requirements

Every resolution MUST include `evidence.md` with file:line citations. Code-level evidence is required — documentation alone is insufficient.

- **This IS evidence:** `hooks.rs:160` shows priority-ordered dispatch — hooks execute in priority order, not registration order.
- **This is NOT evidence:** "I read the code and it looks like hooks use priority ordering."

Use LSP operations (goToDefinition, findReferences, hover) for semantic code understanding. Follow the implementation through function calls, conditionals, and error paths. Cite exact file paths and line numbers for every claim.

Each discrepancy gets a clear verdict: **RESOLVED**, **PARTIALLY RESOLVED**, or **UNRESOLVED**. Unresolved discrepancies may become Wave 3 adversarial challenges.

## Wave 2 Reconciliation

After all focused investigations complete, produce Wave 2 reconciliation notes in `.investigation/wave-2/foreman-notes/reconciliation.md` documenting:
- Resolution status for each investigated discrepancy
- New findings discovered during verification
- Remaining unknowns that may need adversarial testing

## Gate: Transitioning to /adversarial

Before transitioning to `/adversarial`, ensure ALL of the following:

1. **All high-priority discrepancies have been investigated** with code-level evidence — each discrepancy directory contains findings.md and evidence.md with file:line citations
2. **Wave 2 reconciliation notes exist** in `.investigation/wave-2/foreman-notes/reconciliation.md` documenting resolutions, new findings, and remaining unknowns

If any of these conditions are not met, do not transition. Complete the missing work first.

```
mode(operation="set", name="adversarial")
```
---

@parallax-discovery:context/methodology.md
