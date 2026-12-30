# Task 30 — Aggregate confirmed results

[Task index](README.md) · [Original backlog](task_00.md) · [Development plan](dev_plan.md) · [Test plan](test_plan.md)

| Field | Planned value |
|---|---|
| ID | WP-07-03 |
| Package | WP-07 — Feedback and report |
| Status | Open · assignment TBD |
| Target | Jan 12, 2027 |
| Lead | Backend |
| Reviewer | Frontend |
| Lead effort | 4h |
| References | RQ-10, RQ-11 · FR-18 |
| Test coverage | T-10, T-11 |

## Prerequisites

- [29 · WP-07-02](task_29.md) — Implement scorer on fixtures
- [25 · WP-06-02](task_25.md) — Enforce follow-up policy
- [08 · WP-02-03](task_08.md) — Implement early exit

## Completion checklist

- [ ] Apply D-06 follow-up, tie and missing-score rules.
- [ ] Produce summary and revision priority where approved.

**Package milestone.** Replace report fixtures with validated scores, quoted evidence, strengths, improvements, and summary. Reject invented quotes. Handle missing evaluations and label scores as practice guidance.

## Verification

Use these cases for traceability. For preparatory work, attach the relevant fixture or decision and defer full execution until integration.

### T-10

Open each evaluated answer, rescore the same record three times, and include a missing evaluation and a tie.

**Expected result** — Verify strengths, suggestions, supporting quotes, dimensions, summary, practice notice, and D-06 aggregation. Check repeatability under SC-3.

### T-11

Cancel early exit, then confirm with zero and two confirmed answers in separate runs.

**Expected result** — Cancel resumes. Zero returns to setup. Two produce a report containing only those two.

## Evidence and review

- [ ] Link the deliverable or commit and record the build or fixture used.
- [ ] Record observed results, exceptions, and linked defects without personal data.
- [ ] Obtain peer review and update the backlog. A documented failed test still requires release follow-up.

## Dependent tasks

- [31 · WP-07-04](task_31.md) — Render report
