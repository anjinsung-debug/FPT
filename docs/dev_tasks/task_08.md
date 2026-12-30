# Task 08 — Implement early exit

[Task index](README.md) · [Original backlog](task_00.md) · [Development plan](dev_plan.md) · [Test plan](test_plan.md)

| Field | Planned value |
|---|---|
| ID | WP-02-03 |
| Package | WP-02 — Session controller |
| Status | Open · assignment TBD |
| Target | Jan 6, 2027 |
| Lead | Backend |
| Reviewer | Frontend |
| Lead effort | 3h |
| References | RQ-11, RQ-13 · FR-20 |
| Test coverage | T-11 |

## Prerequisites

- [06 · WP-02-01](task_06.md) — Implement session states

## Completion checklist

- [ ] Cancel resumes.
- [ ] Zero answers return to setup.
- [ ] Two confirmed answers yield a partial report.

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

- [09 · WP-02-04](task_09.md) — Verify typed harness
- [30 · WP-07-03](task_30.md) — Aggregate confirmed results
