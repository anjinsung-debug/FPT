# Task 17 — Generate grounded prompts

[Task index](README.md) · [Original backlog](task_00.md) · [Development plan](dev_plan.md) · [Test plan](test_plan.md)

| Field | Planned value |
|---|---|
| ID | WP-04-03 |
| Package | WP-04 — Question generation |
| Status | Open · assignment TBD |
| Target | Jan 7, 2027 |
| Lead | AI |
| Reviewer | Integration and delivery |
| Lead effort | 4h |
| References | RQ-3, RQ-5 · S-12 |
| Test coverage | T-3, T-4 |

## Prerequisites

- [15 · WP-04-01](task_15.md) — Externalize job content
- [16 · WP-04-02](task_16.md) — Connect local model adapter

## Completion checklist

- [ ] Use reviewed letter and job.
- [ ] Check exact evidence and distinguish D-05 generic prompts from personal claims.

**Package milestone.** Load role files for IT development, marketing, and sales and customer service. Generate role-specific questions from three test letters, validate source sentences, and demonstrate a fourth role without code edits.

## Verification

Use these cases for traceability. For preparatory work, attach the relevant fixture or decision and defer full execution until integration.

### T-3

Use one letter with all three jobs. Add a fourth job file without a code change.

**Expected result** — Relevant topics change with the selection. The additional job completes the flow.

### T-4

Generate questions for three fictional letters and compare each personalized claim with its source. Supply an invalid evidence sentence.

**Expected result** — Every personal claim is supported. Reject or replace invalid items. No invented experience reaches the student.

## Evidence and review

- [ ] Link the deliverable or commit and record the build or fixture used.
- [ ] Record observed results, exceptions, and linked defects without personal data.
- [ ] Obtain peer review and update the backlog. A documented failed test still requires release follow-up.

## Dependent tasks

- [18 · WP-04-04](task_18.md) — Review question sources
- [24 · WP-06-01](task_24.md) — Classify missing details
