# Task 19 — Synthesize and replay prompts

[Task index](README.md) · [Original backlog](task_00.md) · [Development plan](dev_plan.md) · [Test plan](test_plan.md)

| Field | Planned value |
|---|---|
| ID | WP-05-01 |
| Package | WP-05 — Speech and review |
| Status | Open · assignment TBD |
| Target | Jan 6, 2027 |
| Lead | Speech |
| Reviewer | Frontend |
| Lead effort | 4h |
| References | RQ-6 · S-22 |
| Test coverage | T-1 |

## Prerequisites

- [03 · WP-01-03](task_03.md) — Benchmark candidate laptop
- [04 · WP-01-04](task_04.md) — Publish interface fixtures

## Completion checklist

- [ ] Use interview language and cache current audio.
- [ ] Replay without resynthesis.
- [ ] Show text on failure.

**Package milestone.** Connect local TTS and STT. Show recording time, reuse replay audio, review transcripts, and handle silence, denial, and failed playback. Confirm only the selected attempt.

## Verification

Use these cases for traceability. For preparatory work, attach the relevant fixture or decision and defer full execution until integration.

### T-1

Start with a fictional letter in each target language. Complete every prompt by voice and replay one.

**Expected result** — Approved question count and mix, correct audio and transcript language, visible timer, review, and report in the agreed language.

## Evidence and review

- [ ] Link the deliverable or commit and record the build or fixture used.
- [ ] Record observed results, exceptions, and linked defects without personal data.
- [ ] Obtain peer review and update the backlog. A documented failed test still requires release follow-up.

## Dependent tasks

- [21 · WP-05-03](task_21.md) — Connect review and retry
