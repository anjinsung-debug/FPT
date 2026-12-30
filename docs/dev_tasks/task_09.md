# Task 09 — Verify typed harness

[Task index](README.md) · [Original backlog](task_00.md) · [Development plan](dev_plan.md) · [Test plan](test_plan.md)

| Field | Planned value |
|---|---|
| ID | WP-02-04 |
| Package | WP-02 — Session controller |
| Status | Open · assignment TBD |
| Target | Jan 6, 2027 |
| Lead | Backend |
| Reviewer | Integration and delivery |
| Lead effort | 2h |
| References | RQ-8, RQ-11 · FR-16 |
| Test coverage | T-11, T-17 |

## Prerequisites

- [07 · WP-02-02](task_07.md) — Protect answer commits
- [08 · WP-02-03](task_08.md) — Implement early exit

## Completion checklist

- [ ] Record a fixture run with restart, early exit and stale events.
- [ ] Label simulated outputs explicitly.

**Package milestone.** Implement session transitions and a typed test path. A sample session reaches a report. Duplicate submissions create one confirmed answer. Early exit works with zero or two answers.

## Verification

Use these cases for traceability. For preparatory work, attach the relevant fixture or decision and defer full execution until integration.

### T-11

Cancel early exit, then confirm with zero and two confirmed answers in separate runs.

**Expected result** — Cancel resumes. Zero returns to setup. Two produce a report containing only those two.

### T-17

Double-submit an answer, interrupt inference, and deliver an old response after reset.

**Expected result** — One confirmation only. Ignore stale output. Offer a safe next action.

## Evidence and review

- [ ] Link the deliverable or commit and record the build or fixture used.
- [ ] Record observed results, exceptions, and linked defects without personal data.
- [ ] Obtain peer review and update the backlog. A documented failed test still requires release follow-up.

## Dependent tasks

- [12 · WP-03-03](task_12.md) — Review typed demonstration
