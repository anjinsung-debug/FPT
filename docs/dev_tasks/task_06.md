# Task 06 — Implement session states

[Task index](README.md) · [Original backlog](task_00.md) · [Development plan](dev_plan.md) · [Test plan](test_plan.md)

| Field | Planned value |
|---|---|
| ID | WP-02-01 |
| Package | WP-02 — Session controller |
| Status | Open · assignment TBD |
| Target | Jan 5, 2027 |
| Lead | Backend |
| Reviewer | Frontend |
| Lead effort | 4h |
| References | RQ-7, RQ-11 · FR-20 |
| Test coverage | T-11 |

## Prerequisites

- [04 · WP-01-04](task_04.md) — Publish interface fixtures

## Completion checklist

- [ ] Exercise setup through report with typed fixtures.
- [ ] Track current question and confirmed text separately.

**Package milestone.** Implement session transitions and a typed test path. A sample session reaches a report. Duplicate submissions create one confirmed answer. Early exit works with zero or two answers.

## Verification

Use these cases for traceability. For preparatory work, attach the relevant fixture or decision and defer full execution until integration.

### T-11

Cancel early exit, then confirm with zero and two confirmed answers in separate runs.

**Expected result** — Cancel resumes. Zero returns to setup. Two produce a report containing only those two.

## Evidence and review

- [ ] Link the deliverable or commit and record the build or fixture used.
- [ ] Record observed results, exceptions, and linked defects without personal data.
- [ ] Obtain peer review and update the backlog. A documented failed test still requires release follow-up.

## Dependent tasks

- [07 · WP-02-02](task_07.md) — Protect answer commits
- [08 · WP-02-03](task_08.md) — Implement early exit
- [11 · WP-03-02](task_11.md) — Connect seven UI states
- [24 · WP-06-01](task_24.md) — Classify missing details
