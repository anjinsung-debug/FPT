# Task 46 — Resolve release blockers

[Task index](README.md) · [Original backlog](task_00.md) · [Development plan](dev_plan.md) · [Test plan](test_plan.md)

| Field | Planned value |
|---|---|
| ID | WP-10-01 |
| Package | WP-10 — Release preparation |
| Status | Open · assignment TBD |
| Target | Jan 18, 2027 |
| Lead | Backend |
| Reviewer | Integration and delivery |
| Lead effort | 4h |
| References | RQ-12, RQ-13 · S-41 |
| Test coverage | T-12, T-16, T-17 |

## Prerequisites

- [45 · WP-09-09](task_45.md) — Triage release gaps

## Completion checklist

- [ ] Assign each defect to its component owner.
- [ ] Attach linked fix and peer retest evidence or record a blocked release.

**Package milestone.** Reproduce installation, retest fixes, exercise rollback, and package the reviewed build, demonstration script, and evidence for rehearsal.

## Verification

Use these cases for traceability. For preparatory work, attach the relevant fixture or decision and defer full execution until integration.

### T-12

Use synthetic marker text. Restart, close the page, and interrupt the service in separate sessions. Inspect memory, UI, logs, and temporary files.

**Expected result** — Transcribed audio is released under the draft policy. No previous content appears after reset. Verify cleanup against D-07 including interrupted startup.

### T-16

Inspect local binding and origin rules. Use controlled invalid input and a harmless markup string. Check logs.

**Expected result** — Reject invalid operations, render text literally, and keep private content out of diagnostics.

### T-17

Double-submit an answer, interrupt inference, and deliver an old response after reset.

**Expected result** — One confirmation only. Ignore stale output. Offer a safe next action.

## Evidence and review

- [ ] Link the deliverable or commit and record the build or fixture used.
- [ ] Record observed results, exceptions, and linked defects without personal data.
- [ ] Obtain peer review and update the backlog. A documented failed test still requires release follow-up.

## Dependent tasks

- [47 · WP-10-02](task_47.md) — Reproduce candidate
