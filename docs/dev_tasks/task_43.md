# Task 43 — Measure recognition quality

[Task index](README.md) · [Original backlog](task_00.md) · [Development plan](dev_plan.md) · [Test plan](test_plan.md)

| Field | Planned value |
|---|---|
| ID | WP-09-07 |
| Package | WP-09 — Evaluation and triage |
| Status | Open · assignment TBD |
| Target | Jan 14, 2027 |
| Lead | Speech |
| Reviewer | Frontend |
| Lead effort | 4h |
| References | RQ-7 · SC-4 |
| Test coverage | T-7, T-20 |

## Prerequisites

- [40 · WP-09-04](task_40.md) — Prepare speech set
- [36 · WP-08-04](task_36.md) — Qualify integrated build

## Completion checklist

- [ ] Report character errors, reference lengths and retry counts by language.

**Package milestone.** Execute the measurement plan, review student outcomes, agree thresholds, and assign defects. Begin recruitment at kick-off and prepare fixtures by Jan 8.

## Verification

Use these cases for traceability. For preparatory work, attach the relevant fixture or decision and defer full execution until integration.

### T-7

Check a working microphone, deny access, disconnect, submit silence, and simulate STT failure.

**Expected result** — Show accurate status. Never score empty input. Offer retry and, if approved, complete a typed session.

### T-20

Run the measurement campaign below with pinned versions and record resource use.

**Expected result** — Report each metric with its denominator. Compare with approved limits. Unresolved acceptance remains TBD.

## Evidence and review

- [ ] Link the deliverable or commit and record the build or fixture used.
- [ ] Record observed results, exceptions, and linked defects without personal data.
- [ ] Obtain peer review and update the backlog. A documented failed test still requires release follow-up.

## Dependent tasks

- [45 · WP-09-09](task_45.md) — Triage release gaps
