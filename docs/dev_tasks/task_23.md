# Task 23 — Test voice paths

[Task index](README.md) · [Original backlog](task_00.md) · [Development plan](dev_plan.md) · [Test plan](test_plan.md)

| Field | Planned value |
|---|---|
| ID | WP-05-05 |
| Package | WP-05 — Speech and review |
| Status | Open · assignment TBD |
| Target | Jan 8, 2027 |
| Lead | Speech |
| Reviewer | Integration and delivery |
| Lead effort | 3h |
| References | RQ-6, RQ-7, RQ-8 · S-23 |
| Test coverage | T-1, T-7, T-9 |

## Prerequisites

- [21 · WP-05-03](task_21.md) — Connect review and retry

## Completion checklist

- [ ] Log replay, denial, silence and replacement results.
- [ ] Track D-03 branches separately until approved.

**Package milestone.** Connect local TTS and STT. Show recording time, reuse replay audio, review transcripts, and handle silence, denial, and failed playback. Confirm only the selected attempt.

## Verification

Use these cases for traceability. For preparatory work, attach the relevant fixture or decision and defer full execution until integration.

### T-1

Start with a fictional letter in each target language. Complete every prompt by voice and replay one.

**Expected result** — Approved question count and mix, correct audio and transcript language, visible timer, review, and report in the agreed language.

### T-7

Check a working microphone, deny access, disconnect, submit silence, and simulate STT failure.

**Expected result** — Show accurate status. Never score empty input. Offer retry and, if approved, complete a typed session.

### T-9

Replace an attempt and edit text if approved. Inject a fabricated evidence quote.

**Expected result** — Only confirmed text drives questions and feedback. Suppress the false quote.

## Evidence and review

- [ ] Link the deliverable or commit and record the build or fixture used.
- [ ] Record observed results, exceptions, and linked defects without personal data.
- [ ] Obtain peer review and update the backlog. A documented failed test still requires release follow-up.

## Dependent tasks

- [36 · WP-08-04](task_36.md) — Qualify integrated build
