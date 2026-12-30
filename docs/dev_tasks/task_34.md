# Task 34 — Instrument processing stages

[Task index](README.md) · [Original backlog](task_00.md) · [Development plan](dev_plan.md) · [Test plan](test_plan.md)

| Field | Planned value |
|---|---|
| ID | WP-08-02 |
| Package | WP-08 — Integration and recovery |
| Status | Open · assignment TBD |
| Target | Jan 11, 2027 |
| Lead | Speech |
| Reviewer | Backend |
| Lead effort | 3h |
| References | RQ-14 · S-30 |
| Test coverage | T-14 |

## Prerequisites

- [21 · WP-05-03](task_21.md) — Connect review and retry
- [16 · WP-04-02](task_16.md) — Connect local model adapter

## Completion checklist

- [ ] Separate user review, model load, STT, inference, TTS and reporting times without recording personal content.

**Package milestone.** Connect the complete offline session, including reset and recovery. Verify no external AI transfer, no content in logs, and cleanup after reset, closure, or interruption.

## Verification

Use these cases for traceability. For preparatory work, attach the relevant fixture or decision and defer full execution until integration.

### T-14

Observe waiting states. Inject malformed output twice per model operation, fail synthesis, and interrupt report creation.

**Expected result** — Show current step. Retry malformed output once, then use a generic prompt, skip follow-up, or flag missing feedback. Keep text readable and preserve confirmed inputs for retry.

## Evidence and review

- [ ] Link the deliverable or commit and record the build or fixture used.
- [ ] Record observed results, exceptions, and linked defects without personal data.
- [ ] Obtain peer review and update the backlog. A documented failed test still requires release follow-up.

## Dependent tasks

- [35 · WP-08-03](task_35.md) — Exercise recovery cases
