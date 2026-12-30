# Task 11 — Connect seven UI states

[Task index](README.md) · [Original backlog](task_00.md) · [Development plan](dev_plan.md) · [Test plan](test_plan.md)

| Field | Planned value |
|---|---|
| ID | WP-03-02 |
| Package | WP-03 — Browser interface |
| Status | Open · assignment TBD |
| Target | Jan 6, 2027 |
| Lead | Frontend |
| Reviewer | Integration and delivery |
| Lead effort | 4h |
| References | RQ-2, RQ-14 · NFR-3 |
| Test coverage | T-2, T-14 |

## Prerequisites

- [10 · WP-03-01](task_10.md) — Build setup form
- [06 · WP-02-01](task_06.md) — Implement session states

## Completion checklist

- [ ] Show preparation, question number, review, scoring and report with visible next actions.
- [ ] Support restart.

**Package milestone.** Connect setup, preparation, question, answer, review, scoring, and report states. Reject empty input, preserve progress on language change, and restart cleanly. Use fixtures until adapters are ready.

## Verification

Use these cases for traceability. For preparatory work, attach the relevant fixture or decision and defer full execution until integration.

### T-2

Switch display languages before start, during review, and on the report.

**Expected result** — UI changes without losing input, answers, or position. Interview language stays fixed. Check feedback against D-02.

### T-14

Observe waiting states. Inject malformed output twice per model operation, fail synthesis, and interrupt report creation.

**Expected result** — Show current step. Retry malformed output once, then use a generic prompt, skip follow-up, or flag missing feedback. Keep text readable and preserve confirmed inputs for retry.

## Evidence and review

- [ ] Link the deliverable or commit and record the build or fixture used.
- [ ] Record observed results, exceptions, and linked defects without personal data.
- [ ] Obtain peer review and update the backlog. A documented failed test still requires release follow-up.

## Dependent tasks

- [12 · WP-03-03](task_12.md) — Review typed demonstration
- [14 · WP-03-05](task_14.md) — Verify integrated UI
- [21 · WP-05-03](task_21.md) — Connect review and retry
- [31 · WP-07-04](task_31.md) — Render report
