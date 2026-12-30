# Task 35 — Exercise recovery cases

[Task index](README.md) · [Original backlog](task_00.md) · [Development plan](dev_plan.md) · [Test plan](test_plan.md)

| Field | Planned value |
|---|---|
| ID | WP-08-03 |
| Package | WP-08 — Integration and recovery |
| Status | Open · assignment TBD |
| Target | Jan 12, 2027 |
| Lead | Integration and delivery |
| Reviewer | Backend |
| Lead effort | 4h |
| References | RQ-12, RQ-13, RQ-14 · S-46 |
| Test coverage | T-12, T-14, T-16, T-17 |

## Prerequisites

- [33 · WP-08-01](task_33.md) — Restrict session data
- [34 · WP-08-02](task_34.md) — Instrument processing stages

## Completion checklist

- [ ] Inject malformed output, stale events and interruptions.
- [ ] Inspect logs and temporary files.
- [ ] Record any residual data.

**Package milestone.** Connect the complete offline session, including reset and recovery. Verify no external AI transfer, no content in logs, and cleanup after reset, closure, or interruption.

## Verification

Use these cases for traceability. For preparatory work, attach the relevant fixture or decision and defer full execution until integration.

### T-12

Use synthetic marker text. Restart, close the page, and interrupt the service in separate sessions. Inspect memory, UI, logs, and temporary files.

**Expected result** — Transcribed audio is released under the draft policy. No previous content appears after reset. Verify cleanup against D-07 including interrupted startup.

### T-14

Observe waiting states. Inject malformed output twice per model operation, fail synthesis, and interrupt report creation.

**Expected result** — Show current step. Retry malformed output once, then use a generic prompt, skip follow-up, or flag missing feedback. Keep text readable and preserve confirmed inputs for retry.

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

- [36 · WP-08-04](task_36.md) — Qualify integrated build
