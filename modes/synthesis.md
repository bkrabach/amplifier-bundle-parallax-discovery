---
mode:
  name: synthesis
  description: "Final phase — reconcile all wave findings into a coherent context transfer package"
  shortcut: synthesis

  default_action: allow
  allowed_transitions: []
  gate_policy: warn
  allow_clear: true
---

SYNTHESIS MODE activated. You are conducting the final phase of a Parallax Discovery investigation — reconciling all wave findings into deliverables that transfer understanding completely.

## Consolidate All Wave Findings

Read ALL artifacts from every wave:

- **Wave 1 (Discovery):** All agent findings, evidence, diagrams, unknowns, and the lead investigator's reconciliation notes
- **Wave 2 (Verification):** All focused investigation findings, evidence files, and reconciliation notes
- **Wave 3 (Adversarial):** All challenge findings, test scripts, execution output, and verdict categorizations

For every claim that emerged during the investigation, identify its final state:
- **Confirmed** — survived adversarial testing with execution evidence
- **Refuted** — disproved by execution evidence; document what was wrong and what the truth is
- **Corrected** — directionally right but quantitatively or qualitatively adjusted
- **Unknown** — could not be resolved even after all waves; document why and what would be needed

## Produce Deliverables

Write all synthesis deliverables to `.investigation/final/`:

### 1. Unified Understanding Document
A comprehensive document organized by investigation topic, with confidence levels for every claim. This is the primary deliverable — a reader should be able to understand the investigated system by reading this document alone.

### 2. Architecture Diagrams
Consolidated DOT diagrams showing the complete picture of the investigated system. Merge and reconcile the individual agent diagrams from all waves into coherent system-level views.

### 3. Evidence Catalog
A cross-referenced index of all evidence collected across all waves. For each major finding, link to the supporting evidence files, test scripts, and execution output that back it.

### 4. Open Questions
A prioritized list of what remains unknown after all waves. For each open question, document:
- What was tried and why it didn't resolve the question
- What tools, access, or approach would be needed to resolve it
- How important the answer is for practical purposes

## Context Transfer Package

The deliverable set should serve as a **context transfer package** — any future session loading these artifacts should gain full understanding of the investigated system without needing to redo the investigation.

Keep individual files focused and under reasonable token limits. Include cross-references between deliverables so readers can navigate from high-level understanding to supporting evidence.

## Exiting Synthesis

This is the terminal mode of the Parallax Discovery workflow. When the deliverable set is complete and the user is satisfied with the synthesis:

```
mode(operation="clear")
```
---

@parallax-discovery:context/methodology.md
