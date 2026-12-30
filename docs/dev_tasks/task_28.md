# Task 28 — Draft rating anchors

[Task index](README.md) · [Original backlog](task_00.md) · [Development plan](dev_plan.md) · [Test plan](test_plan.md)

| Field | Planned value |
|---|---|
| ID | WP-07-01 |
| Package | WP-07 — Feedback and report |
| Status | Open · assignment TBD |
| Target | Jan 6, 2027 |
| Lead | Integration and delivery |
| Reviewer | AI |
| Lead effort | 3h |
| References | RQ-10, RQ-11 · FR-18 |
| Test coverage | T-10 |

## Prerequisites

- [01 · WP-01-01](task_01.md) — Open decision log

## Completion checklist

- [ ] Document D-06 examples for 1, 3 and 5 on all four dimensions.
- [ ] Record unresolved aggregation rules.

**Package milestone.** Replace report fixtures with validated scores, quoted evidence, strengths, improvements, and summary. Reject invented quotes. Handle missing evaluations and label scores as practice guidance.

## Verification

Use these cases for traceability. For preparatory work, attach the relevant fixture or decision and defer full execution until integration.

### T-10

Open each evaluated answer, rescore the same record three times, and include a missing evaluation and a tie.

**Expected result** — Verify strengths, suggestions, supporting quotes, dimensions, summary, practice notice, and D-06 aggregation. Check repeatability under SC-3.

## Evidence and review

- [ ] Link the deliverable or commit and record the build or fixture used.
- [ ] Record observed results, exceptions, and linked defects without personal data.
- [ ] Obtain peer review and update the backlog. A documented failed test still requires release follow-up.

## Dependent tasks

- [29 · WP-07-02](task_29.md) — Implement scorer on fixtures
- [39 · WP-09-03](task_39.md) — Prepare human ratings
