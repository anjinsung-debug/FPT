# Task 49 — Record offline demonstration runs

[Task index](README.md) · [Original backlog](task_00.md) · [Development plan](dev_plan.md) · [Test plan](test_plan.md)

| Field | Planned value |
|---|---|
| ID | WP-10-04 |
| Package | WP-10 — Release preparation |
| Status | Open · assignment TBD |
| Target | Jan 20, 2027 |
| Lead | Speech |
| Reviewer | AI |
| Lead effort | 3h |
| References | RQ-1, RQ-12 · SC-1 |
| Test coverage | T-1, T-13 |

## Prerequisites

- [47 · WP-10-02](task_47.md) — Reproduce candidate

## Completion checklist

- [ ] Complete three disconnected sessions across the target languages.
- [ ] Log interruptions and approved scope exceptions.

**Package milestone.** Reproduce installation, retest fixes, exercise rollback, and package the reviewed build, demonstration script, and evidence for rehearsal.

## Verification

Use these cases for traceability. For preparatory work, attach the relevant fixture or decision and defer full execution until integration.

### T-1

Start with a fictional letter in each target language. Complete every prompt by voice and replay one.

**Expected result** — Approved question count and mix, correct audio and transcript language, visible timer, review, and report in the agreed language.

### T-13

After installation, disconnect external networking before launch. Run a spoken interview and inspect application connections.

**Expected result** — All required local components work through report. No external AI requests or personal transfers. If Neon is approved, verify the local snapshot.

## Evidence and review

- [ ] Link the deliverable or commit and record the build or fixture used.
- [ ] Record observed results, exceptions, and linked defects without personal data.
- [ ] Obtain peer review and update the backlog. A documented failed test still requires release follow-up.

## Dependent tasks

- [50 · WP-10-05](task_50.md) — Package release evidence
