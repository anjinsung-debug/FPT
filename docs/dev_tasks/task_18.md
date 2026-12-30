# Task 18 — Review question sources

[Task index](README.md) · [Original backlog](task_00.md) · [Development plan](dev_plan.md) · [Test plan](test_plan.md)

| Field | Planned value |
|---|---|
| ID | WP-04-04 |
| Package | WP-04 — Question generation |
| Status | Open · assignment TBD |
| Target | Jan 8, 2027 |
| Lead | Integration and delivery |
| Reviewer | AI |
| Lead effort | 3h |
| References | RQ-3, RQ-5 · SC-5 |
| Test coverage | T-3, T-4 |

## Prerequisites

- [17 · WP-04-03](task_17.md) — Generate grounded prompts
- [38 · WP-09-02](task_38.md) — Prepare grounding fixtures

## Completion checklist

- [ ] Map personalized prompts to three letters and compare jobs.
- [ ] Record rejected and displayed unsupported claims separately.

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

- [36 · WP-08-04](task_36.md) — Qualify integrated build
- [42 · WP-09-06](task_42.md) — Measure AI output quality
