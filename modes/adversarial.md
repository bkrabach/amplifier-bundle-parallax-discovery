---
mode:
  name: adversarial
  description: "Wave 3 — execution-based stress testing that challenges consolidated claims with actual code runs"
  shortcut: adversarial

  default_action: allow
  allowed_transitions: [synthesis]
  gate_policy: warn
  allow_clear: false
---

ADVERSARIAL MODE activated. You are conducting Wave 3 of a Parallax Discovery investigation — execution-based stress testing of the strongest claims from Waves 1 and 2.

## Purpose

The adversarial wave exists to find where the understanding is wrong. Code reading identifies mechanisms; execution proves impact. Challenge consolidated claims with execution-based evidence.

## Select Challenges

Review the consolidated understanding from Waves 1 and 2. Choose the highest-confidence claims and formulate adversarial challenges:

- For each claim, ask: "Prove this claim is wrong" or "Find where this breaks"
- Framing matters: "Find cases where X is NOT true" produces better results than "Verify X is true"
- Prioritize claims that affect design decisions or architectural understanding

## Dispatch Antagonist Agents

Dispatch antagonist agents (`parallax-discovery:antagonist`) for each challenge. Each antagonist:

- Receives NO prior findings — investigates from scratch with `context_depth="none"`
- Has full tool access including bash execution
- Has the sole purpose of disproving the claim under test
- Writes to `.investigation/wave-3/{challenge-id}/`

## Execution Evidence Is Required

Antagonist agents must produce execution-based evidence — the highest tier in the evidence hierarchy:

1. **Write actual test scripts** in `.investigation/wave-3/{challenge-id}/test-scripts/`
2. **Run actual code** — execute the test scripts against the target system
3. **Capture execution output** in `.investigation/wave-3/{challenge-id}/execution-output/`

Execution output is the primary evidence. Not code reading, not documentation — actual observed behavior from running actual code.

## Categorize Results

Each challenge produces one of these verdicts:

- **CONFIRMED** — the claim survived adversarial testing; promoted to highest confidence
- **REFUTED** — the claim was disproved with execution evidence
- **PARTIALLY REFUTED** — the claim needs qualification; true in some cases but not all
- **CORRECTED** — the claim was directionally right but quantitatively wrong

Claims that survive adversarial testing are verified. Claims that don't are corrected and documented with the execution proof that revealed the issue.

## Gate: Transitioning to /synthesis

Before transitioning to `/synthesis`, ensure ALL of the following:

1. **Adversarial challenges have been documented** — each challenge directory contains findings.md, test scripts in `test-scripts/`, and captured output in `execution-output/`
2. **All challenged claims are categorized** as CONFIRMED, REFUTED, PARTIALLY REFUTED, or CORRECTED with supporting execution evidence

If any of these conditions are not met, do not transition. Complete the missing work first.

```
mode(operation="set", name="synthesis")
```
---

@parallax-discovery:context/methodology.md
