# Task 16 — Connect local model adapter

[Task index](README.md) · [Original backlog](task_00.md) · [Development plan](dev_plan.md) · [Test plan](test_plan.md)

| Field | Planned value |
|---|---|
| ID | WP-04-02 |
| Package | WP-04 — Question generation |
| Status | Open · assignment TBD |
| Target | Jan 6, 2027 |
| Lead | AI |
| Reviewer | Backend |
| Lead effort | 4h |
| References | RQ-5 · S-10 |
| Test coverage | T-4, T-14 |

## Prerequisites

- [04 · WP-01-04](task_04.md) — Publish interface fixtures
- [03 · WP-01-03](task_03.md) — Benchmark candidate laptop

## Completion checklist

- [ ] Validate structured responses.
- [ ] Retry malformed output once and return a typed failure on repetition.

**Package milestone.** Load role files for IT development, marketing, and sales and customer service. Generate role-specific questions from three test letters, validate source sentences, and demonstrate a fourth role without code edits.

## Verification

Use these cases for traceability. For preparatory work, attach the relevant fixture or decision and defer full execution until integration.

### T-4

Generate questions for three fictional letters and compare each personalized claim with its source. Supply an invalid evidence sentence.

**Expected result** — Every personal claim is supported. Reject or replace invalid items. No invented experience reaches the student.

### T-14

Observe waiting states. Inject malformed output twice per model operation, fail synthesis, and interrupt report creation.

**Expected result** — Show current step. Retry malformed output once, then use a generic prompt, skip follow-up, or flag missing feedback. Keep text readable and preserve confirmed inputs for retry.

## Evidence and review

- [ ] Link the deliverable or commit and record the build or fixture used.
- [ ] Record observed results, exceptions, and linked defects without personal data.
- [ ] Obtain peer review and update the backlog. A documented failed test still requires release follow-up.

## Dependent tasks

- [17 · WP-04-03](task_17.md) — Generate grounded prompts
- [29 · WP-07-02](task_29.md) — Implement scorer on fixtures
- [34 · WP-08-02](task_34.md) — Instrument processing stages
