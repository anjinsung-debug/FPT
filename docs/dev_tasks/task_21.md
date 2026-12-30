# Task 21 — Connect review and retry

[Task index](README.md) · [Original backlog](task_00.md) · [Development plan](dev_plan.md) · [Test plan](test_plan.md)

| Field | Planned value |
|---|---|
| ID | WP-05-03 |
| Package | WP-05 — Speech and review |
| Status | Open · assignment TBD |
| Target | Jan 8, 2027 |
| Lead | Frontend |
| Reviewer | Speech |
| Lead effort | 3h |
| References | RQ-6, RQ-7 · FR-15 |
| Test coverage | T-1, T-9 |

## Prerequisites

- [19 · WP-05-01](task_19.md) — Synthesize and replay prompts
- [20 · WP-05-02](task_20.md) — Capture and transcribe
- [11 · WP-03-02](task_11.md) — Connect seven UI states

## Completion checklist

- [ ] Display transcript and allow re-recording.
- [ ] Only confirmed text reaches the controller.

**Package milestone.** Connect local TTS and STT. Show recording time, reuse replay audio, review transcripts, and handle silence, denial, and failed playback. Confirm only the selected attempt.

## Verification

Use these cases for traceability. For preparatory work, attach the relevant fixture or decision and defer full execution until integration.

### T-1

Start with a fictional letter in each target language. Complete every prompt by voice and replay one.

**Expected result** — Approved question count and mix, correct audio and transcript language, visible timer, review, and report in the agreed language.

### T-9

Replace an attempt and edit text if approved. Inject a fabricated evidence quote.

**Expected result** — Only confirmed text drives questions and feedback. Suppress the false quote.

## Evidence and review

- [ ] Link the deliverable or commit and record the build or fixture used.
- [ ] Record observed results, exceptions, and linked defects without personal data.
- [ ] Obtain peer review and update the backlog. A documented failed test still requires release follow-up.

## Dependent tasks

- [14 · WP-03-05](task_14.md) — Verify integrated UI
- [23 · WP-05-05](task_23.md) — Test voice paths
- [26 · WP-06-03](task_26.md) — Show follow-up context
- [34 · WP-08-02](task_34.md) — Instrument processing stages
