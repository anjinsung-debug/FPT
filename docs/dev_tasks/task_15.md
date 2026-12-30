# Task 15 — Externalize job content

[Task index](README.md) · [Original backlog](task_00.md) · [Development plan](dev_plan.md) · [Test plan](test_plan.md)

| Field | Planned value |
|---|---|
| ID | WP-04-01 |
| Package | WP-04 — Question generation |
| Status | Open · assignment TBD |
| Target | Jan 5, 2027 |
| Lead | AI |
| Reviewer | Frontend |
| Lead effort | 3h |
| References | RQ-3 · S-32 |
| Test coverage | T-3 |

## Prerequisites

- [04 · WP-01-04](task_04.md) — Publish interface fixtures

## Completion checklist

- [ ] Load three job profiles, common prompts and translations.
- [ ] Demonstrate a fourth job by adding a file.

**Package milestone.** Load role files for IT development, marketing, and sales and customer service. Generate role-specific questions from three test letters, validate source sentences, and demonstrate a fourth role without code edits.

## Verification

Use these cases for traceability. For preparatory work, attach the relevant fixture or decision and defer full execution until integration.

### T-3

Use one letter with all three jobs. Add a fourth job file without a code change.

**Expected result** — Relevant topics change with the selection. The additional job completes the flow.

## Evidence and review

- [ ] Link the deliverable or commit and record the build or fixture used.
- [ ] Record observed results, exceptions, and linked defects without personal data.
- [ ] Obtain peer review and update the backlog. A documented failed test still requires release follow-up.

## Dependent tasks

- [17 · WP-04-03](task_17.md) — Generate grounded prompts
