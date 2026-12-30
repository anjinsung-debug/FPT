# Task 22 — Support recovery options [D-03]

[Task index](README.md) · [Original backlog](task_00.md) · [Development plan](dev_plan.md) · [Test plan](test_plan.md)

| Field | Planned value |
|---|---|
| ID | WP-05-04 |
| Package | WP-05 — Speech and review |
| Status | Open · assignment TBD |
| Target | Jan 8, 2027 |
| Lead | Backend |
| Reviewer | Frontend |
| Lead effort | 3h |
| References | RQ-7, RQ-8 · FR-16 |
| Test coverage | T-7, T-9 |

## Prerequisites

- [20 · WP-05-02](task_20.md) — Capture and transcribe
- [07 · WP-02-02](task_07.md) — Protect answer commits

**Scope condition.** D-03 controls typed fallback and editing separately. Test only approved options and document exclusions.

## Completion checklist

- [ ] Enable typing and editing independently when approved.
- [ ] Skip STT for typed input and preserve the final text.

**Package milestone.** Connect local TTS and STT. Show recording time, reuse replay audio, review transcripts, and handle silence, denial, and failed playback. Confirm only the selected attempt.

## Verification

Use these cases for traceability. For preparatory work, attach the relevant fixture or decision and defer full execution until integration.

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

No direct successors in the original backlog.
