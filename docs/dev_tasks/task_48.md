# Task 48 — Coordinate full regression

[Task index](README.md) · [Original backlog](task_00.md) · [Development plan](dev_plan.md) · [Test plan](test_plan.md)

| Field | Planned value |
|---|---|
| ID | WP-10-03 |
| Package | WP-10 — Release preparation |
| Status | Open · assignment TBD |
| Target | Jan 20, 2027 |
| Lead | Frontend |
| Reviewer | Integration and delivery |
| Lead effort | 5h |
| References | RQ-1, RQ-15 · FR-2 |
| Test coverage | T-1, T-15 |

## Prerequisites

- [47 · WP-10-02](task_47.md) — Reproduce candidate

**Scope condition.** Distribute T-1 through T-20 from the full test plan. The cases listed below are primary references only.

## Completion checklist

- [ ] Distribute all applicable T-1–T-20 variants across peers.
- [ ] Attach results, fix retests and explicit exceptions to the exact build.

**Package milestone.** Reproduce installation, retest fixes, exercise rollback, and package the reviewed build, demonstration script, and evidence for rehearsal.

## Verification

Use these cases for traceability. For preparatory work, attach the relevant fixture or decision and defer full execution until integration.

### T-1

Start with a fictional letter in each target language. Complete every prompt by voice and replay one.

**Expected result** — Approved question count and mix, correct audio and transcript language, visible timer, review, and report in the agreed language.

### T-15

Run setup through report in Chrome and Edge at desktop and 375 px widths using only a keyboard.

**Expected result** — No horizontal overflow or inaccessible controls. Focus and next action remain apparent.

## Evidence and review

- [ ] Link the deliverable or commit and record the build or fixture used.
- [ ] Record observed results, exceptions, and linked defects without personal data.
- [ ] Obtain peer review and update the backlog. A documented failed test still requires release follow-up.

## Dependent tasks

- [50 · WP-10-05](task_50.md) — Package release evidence
