# Task 14 — Verify integrated UI

[Task index](README.md) · [Original backlog](task_00.md) · [Development plan](dev_plan.md) · [Test plan](test_plan.md)

| Field | Planned value |
|---|---|
| ID | WP-03-05 |
| Package | WP-03 — Browser interface |
| Status | Open · assignment TBD |
| Target | Jan 13, 2027 |
| Lead | Frontend |
| Reviewer | Speech |
| Lead effort | 3h |
| References | RQ-2, RQ-15 · NFR-4 |
| Test coverage | T-2, T-15 |

## Prerequisites

- [11 · WP-03-02](task_11.md) — Connect seven UI states
- [21 · WP-05-03](task_21.md) — Connect review and retry
- [31 · WP-07-04](task_31.md) — Render report

## Completion checklist

- [ ] Exercise Chrome and Edge at desktop and 375 px.
- [ ] Verify focus, mixed-language behavior and report reset.

**Package milestone.** Connect setup, preparation, question, answer, review, scoring, and report states. Reject empty input, preserve progress on language change, and restart cleanly. Use fixtures until adapters are ready.

## Verification

Use these cases for traceability. For preparatory work, attach the relevant fixture or decision and defer full execution until integration.

### T-2

Switch display languages before start, during review, and on the report.

**Expected result** — UI changes without losing input, answers, or position. Interview language stays fixed. Check feedback against D-02.

### T-15

Run setup through report in Chrome and Edge at desktop and 375 px widths using only a keyboard.

**Expected result** — No horizontal overflow or inaccessible controls. Focus and next action remain apparent.

## Evidence and review

- [ ] Link the deliverable or commit and record the build or fixture used.
- [ ] Record observed results, exceptions, and linked defects without personal data.
- [ ] Obtain peer review and update the backlog. A documented failed test still requires release follow-up.

## Dependent tasks

- [36 · WP-08-04](task_36.md) — Qualify integrated build
