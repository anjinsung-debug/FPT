# Task 29 — Implement scorer on fixtures

[Task index](README.md) · [Original backlog](task_00.md) · [Development plan](dev_plan.md) · [Test plan](test_plan.md)

| Field | Planned value |
|---|---|
| ID | WP-07-02 |
| Package | WP-07 — Feedback and report |
| Status | Open · assignment TBD |
| Target | Jan 11, 2027 |
| Lead | AI |
| Reviewer | Backend |
| Lead effort | 4h |
| References | RQ-10 · S-15 |
| Test coverage | T-9, T-10 |

## Prerequisites

- [28 · WP-07-01](task_28.md) — Draft rating anchors
- [16 · WP-04-02](task_16.md) — Connect local model adapter

## Completion checklist

- [ ] Check ranges, evidence and improvement quotes.
- [ ] Suppress invented evidence and mark unavailable evaluations.

**Package milestone.** Replace report fixtures with validated scores, quoted evidence, strengths, improvements, and summary. Reject invented quotes. Handle missing evaluations and label scores as practice guidance.

## Verification

Use these cases for traceability. For preparatory work, attach the relevant fixture or decision and defer full execution until integration.

### T-9

Replace an attempt and edit text if approved. Inject a fabricated evidence quote.

**Expected result** — Only confirmed text drives questions and feedback. Suppress the false quote.

### T-10

Open each evaluated answer, rescore the same record three times, and include a missing evaluation and a tie.

**Expected result** — Verify strengths, suggestions, supporting quotes, dimensions, summary, practice notice, and D-06 aggregation. Check repeatability under SC-3.

## Evidence and review

- [ ] Link the deliverable or commit and record the build or fixture used.
- [ ] Record observed results, exceptions, and linked defects without personal data.
- [ ] Obtain peer review and update the backlog. A documented failed test still requires release follow-up.

## Dependent tasks

- [30 · WP-07-03](task_30.md) — Aggregate confirmed results
