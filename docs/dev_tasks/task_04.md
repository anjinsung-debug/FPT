# Task 04 — Publish interface fixtures

[Task index](README.md) · [Original backlog](task_00.md) · [Development plan](dev_plan.md) · [Test plan](test_plan.md)

| Field | Planned value |
|---|---|
| ID | WP-01-04 |
| Package | WP-01 — Project setup and environment |
| Status | Open · assignment TBD |
| Target | Jan 4, 2027 |
| Lead | Backend |
| Reviewer | AI |
| Lead effort | 4h |
| References | RQ-5, RQ-7, RQ-10 · S-10 |
| Test coverage | T-19 |

## Prerequisites

- [01 · WP-01-01](task_01.md) — Open decision log

## Completion checklist

- [ ] Version sample requests, valid results, malformed replies, operation IDs and expected error paths.

**Package milestone.** Establish the runnable project, environment manifest, interface examples, and local tool checks. Record language and hardware gaps and nominate a demo laptop.

## Verification

Use these cases for traceability. For preparatory work, attach the relevant fixture or decision and defer full execution until integration.

### T-19

Change one translation and model setting via configuration. Restore the known working versions.

**Expected result** — Changes take effect without source edits. Rollback restores the original configuration and smoke flow.

## Evidence and review

- [ ] Link the deliverable or commit and record the build or fixture used.
- [ ] Record observed results, exceptions, and linked defects without personal data.
- [ ] Obtain peer review and update the backlog. A documented failed test still requires release follow-up.

## Dependent tasks

- [06 · WP-02-01](task_06.md) — Implement session states
- [10 · WP-03-01](task_10.md) — Build setup form
- [15 · WP-04-01](task_15.md) — Externalize job content
- [16 · WP-04-02](task_16.md) — Connect local model adapter
- [19 · WP-05-01](task_19.md) — Synthesize and replay prompts
- [20 · WP-05-02](task_20.md) — Capture and transcribe
