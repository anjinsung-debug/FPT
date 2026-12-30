# Task 32 — Verify scoring flow

[Task index](README.md) · [Original backlog](task_00.md) · [Development plan](dev_plan.md) · [Test plan](test_plan.md)

| Field | Planned value |
|---|---|
| ID | WP-07-05 |
| Package | WP-07 — Feedback and report |
| Status | Open · assignment TBD |
| Target | Jan 13, 2027 |
| Lead | AI |
| Reviewer | Integration and delivery |
| Lead effort | 3h |
| References | RQ-10, RQ-11 · S-16 |
| Test coverage | T-9, T-10, T-11 |

## Prerequisites

- [31 · WP-07-04](task_31.md) — Render report
- [27 · WP-06-04](task_27.md) — Inspect 20 follow-ups

## Completion checklist

- [ ] Compare three scoring runs and check replaced answers, false quotes and partial reports.
- [ ] Record any TBD criteria.

**Package milestone.** Replace report fixtures with validated scores, quoted evidence, strengths, improvements, and summary. Reject invented quotes. Handle missing evaluations and label scores as practice guidance.

## Verification

Use these cases for traceability. For preparatory work, attach the relevant fixture or decision and defer full execution until integration.

### T-9

Replace an attempt and edit text if approved. Inject a fabricated evidence quote.

**Expected result** — Only confirmed text drives questions and feedback. Suppress the false quote.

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

- [36 · WP-08-04](task_36.md) — Qualify integrated build
