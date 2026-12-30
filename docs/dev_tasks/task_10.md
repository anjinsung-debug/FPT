# Task 10 — Build setup form

[Task index](README.md) · [Original backlog](task_00.md) · [Development plan](dev_plan.md) · [Test plan](test_plan.md)

| Field | Planned value |
|---|---|
| ID | WP-03-01 |
| Package | WP-03 — Browser interface |
| Status | Open · assignment TBD |
| Target | Jan 5, 2027 |
| Lead | Frontend |
| Reviewer | Backend |
| Lead effort | 4h |
| References | RQ-1, RQ-2, RQ-3, RQ-4 · FR-1 |
| Test coverage | T-2, T-6 |

## Prerequisites

- [04 · WP-01-04](task_04.md) — Publish interface fixtures

## Completion checklist

- [ ] Select job and languages, paste a letter, block empty input and preserve text on UI change.

**Package milestone.** Connect setup, preparation, question, answer, review, scoring, and report states. Reject empty input, preserve progress on language change, and restart cleanly. Use fixtures until adapters are ready.

## Verification

Use these cases for traceability. For preparatory work, attach the relevant fixture or decision and defer full execution until integration.

### T-2

Switch display languages before start, during review, and on the report.

**Expected result** — UI changes without losing input, answers, or position. Interview language stays fixed. Check feedback against D-02.

### T-6

Submit an empty letter, then supply valid text.

**Expected result** — Explain missing input and stay in setup until corrected.

## Evidence and review

- [ ] Link the deliverable or commit and record the build or fixture used.
- [ ] Record observed results, exceptions, and linked defects without personal data.
- [ ] Obtain peer review and update the backlog. A documented failed test still requires release follow-up.

## Dependent tasks

- [11 · WP-03-02](task_11.md) — Connect seven UI states
- [13 · WP-03-04](task_13.md) — Add approved imports [D-04]
