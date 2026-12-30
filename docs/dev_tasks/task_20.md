# Task 20 — Capture and transcribe

[Task index](README.md) · [Original backlog](task_00.md) · [Development plan](dev_plan.md) · [Test plan](test_plan.md)

| Field | Planned value |
|---|---|
| ID | WP-05-02 |
| Package | WP-05 — Speech and review |
| Status | Open · assignment TBD |
| Target | Jan 7, 2027 |
| Lead | Speech |
| Reviewer | Backend |
| Lead effort | 4h |
| References | RQ-7 · S-20 |
| Test coverage | T-7 |

## Prerequisites

- [03 · WP-01-03](task_03.md) — Benchmark candidate laptop
- [04 · WP-01-04](task_04.md) — Publish interface fixtures

## Completion checklist

- [ ] Check permission, expose recording time, force selected language and reject silence.
- [ ] Release transcribed audio.

**Package milestone.** Connect local TTS and STT. Show recording time, reuse replay audio, review transcripts, and handle silence, denial, and failed playback. Confirm only the selected attempt.

## Verification

Use these cases for traceability. For preparatory work, attach the relevant fixture or decision and defer full execution until integration.

### T-7

Check a working microphone, deny access, disconnect, submit silence, and simulate STT failure.

**Expected result** — Show accurate status. Never score empty input. Offer retry and, if approved, complete a typed session.

## Evidence and review

- [ ] Link the deliverable or commit and record the build or fixture used.
- [ ] Record observed results, exceptions, and linked defects without personal data.
- [ ] Obtain peer review and update the backlog. A documented failed test still requires release follow-up.

## Dependent tasks

- [21 · WP-05-03](task_21.md) — Connect review and retry
- [22 · WP-05-04](task_22.md) — Support recovery options [D-03]
