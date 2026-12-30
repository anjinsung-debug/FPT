# Task 36 — Qualify integrated build

[Task index](README.md) · [Original backlog](task_00.md) · [Development plan](dev_plan.md) · [Test plan](test_plan.md)

| Field | Planned value |
|---|---|
| ID | WP-08-04 |
| Package | WP-08 — Integration and recovery |
| Status | Open · assignment TBD |
| Target | Jan 13, 2027 |
| Lead | Integration and delivery |
| Reviewer | Speech |
| Lead effort | 4h |
| References | RQ-12, RQ-13, RQ-14 · S-01 |
| Test coverage | T-1, T-12, T-13, T-14, T-16, T-17 |

## Prerequisites

- [14 · WP-03-05](task_14.md) — Verify integrated UI
- [18 · WP-04-04](task_18.md) — Review question sources
- [23 · WP-05-05](task_23.md) — Test voice paths
- [32 · WP-07-05](task_32.md) — Verify scoring flow
- [35 · WP-08-03](task_35.md) — Exercise recovery cases

**Scope condition.** If approved, [file imports](task_13.md) and [answer recovery](task_22.md) are additional prerequisites. Include the offline content snapshot check if Neon is used.

## Completion checklist

- [ ] Run offline with real adapters, rerun recovery cases and verify clean restart.
- [ ] Block student trials if privacy or safety checks fail.

**Package milestone.** Connect the complete offline session, including reset and recovery. Verify no external AI transfer, no content in logs, and cleanup after reset, closure, or interruption.

## Verification

Use these cases for traceability. For preparatory work, attach the relevant fixture or decision and defer full execution until integration.

### T-1

Start with a fictional letter in each target language. Complete every prompt by voice and replay one.

**Expected result** — Approved question count and mix, correct audio and transcript language, visible timer, review, and report in the agreed language.

### T-12

Use synthetic marker text. Restart, close the page, and interrupt the service in separate sessions. Inspect memory, UI, logs, and temporary files.

**Expected result** — Transcribed audio is released under the draft policy. No previous content appears after reset. Verify cleanup against D-07 including interrupted startup.

### T-13

After installation, disconnect external networking before launch. Run a spoken interview and inspect application connections.

**Expected result** — All required local components work through report. No external AI requests or personal transfers. If Neon is approved, verify the local snapshot.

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

- [41 · WP-09-05](task_41.md) — Run student sessions
- [42 · WP-09-06](task_42.md) — Measure AI output quality
- [43 · WP-09-07](task_43.md) — Measure recognition quality
- [44 · WP-09-08](task_44.md) — Profile ten full sessions
