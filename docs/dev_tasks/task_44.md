# Task 44 — Profile ten full sessions

[Task index](README.md) · [Original backlog](task_00.md) · [Development plan](dev_plan.md) · [Test plan](test_plan.md)

| Field | Planned value |
|---|---|
| ID | WP-09-08 |
| Package | WP-09 — Evaluation and triage |
| Status | Open · assignment TBD |
| Target | Jan 15, 2027 |
| Lead | Integration and delivery |
| Reviewer | Speech |
| Lead effort | 5h |
| References | RQ-14 · S-44 |
| Test coverage | T-14, T-20 |

## Prerequisites

- [36 · WP-08-04](task_36.md) — Qualify integrated build

## Completion checklist

- [ ] Capture stage timings, failures and peak resource use on the presentation laptop.
- [ ] Propose D-09 limits.

**Package milestone.** Execute the measurement plan, review student outcomes, agree thresholds, and assign defects. Begin recruitment at kick-off and prepare fixtures by Jan 8.

## Verification

Use these cases for traceability. For preparatory work, attach the relevant fixture or decision and defer full execution until integration.

### T-14

Observe waiting states. Inject malformed output twice per model operation, fail synthesis, and interrupt report creation.

**Expected result** — Show current step. Retry malformed output once, then use a generic prompt, skip follow-up, or flag missing feedback. Keep text readable and preserve confirmed inputs for retry.

### T-20

Run the measurement campaign below with pinned versions and record resource use.

**Expected result** — Report each metric with its denominator. Compare with approved limits. Unresolved acceptance remains TBD.

## Evidence and review

- [ ] Link the deliverable or commit and record the build or fixture used.
- [ ] Record observed results, exceptions, and linked defects without personal data.
- [ ] Obtain peer review and update the backlog. A documented failed test still requires release follow-up.

## Dependent tasks

- [45 · WP-09-09](task_45.md) — Triage release gaps
