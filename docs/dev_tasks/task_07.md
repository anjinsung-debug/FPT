# Task 07 — Protect answer commits

[Task index](README.md) · [Original backlog](task_00.md) · [Development plan](dev_plan.md) · [Test plan](test_plan.md)

| Field | Planned value |
|---|---|
| ID | WP-02-02 |
| Package | WP-02 — Session controller |
| Status | Open · assignment TBD |
| Target | Jan 5, 2027 |
| Lead | Backend |
| Reviewer | Integration and delivery |
| Lead effort | 3h |
| References | RQ-7, RQ-13 · S-41 |
| Test coverage | T-17 |

## Prerequisites

- [06 · WP-02-01](task_06.md) — Implement session states

## Completion checklist

- [ ] Unit checks reject duplicate submissions and late responses after reset.

**Package milestone.** Implement session transitions and a typed test path. A sample session reaches a report. Duplicate submissions create one confirmed answer. Early exit works with zero or two answers.

## Verification

Use these cases for traceability. For preparatory work, attach the relevant fixture or decision and defer full execution until integration.

### T-17

Double-submit an answer, interrupt inference, and deliver an old response after reset.

**Expected result** — One confirmation only. Ignore stale output. Offer a safe next action.

## Evidence and review

- [ ] Link the deliverable or commit and record the build or fixture used.
- [ ] Record observed results, exceptions, and linked defects without personal data.
- [ ] Obtain peer review and update the backlog. A documented failed test still requires release follow-up.

## Dependent tasks

- [09 · WP-02-04](task_09.md) — Verify typed harness
- [22 · WP-05-04](task_22.md) — Support recovery options [D-03]
- [25 · WP-06-02](task_25.md) — Enforce follow-up policy
- [33 · WP-08-01](task_33.md) — Restrict session data
