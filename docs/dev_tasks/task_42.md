# Task 42 — Measure AI output quality

[Task index](README.md) · [Original backlog](task_00.md) · [Development plan](dev_plan.md) · [Test plan](test_plan.md)

| Field | Planned value |
|---|---|
| ID | WP-09-06 |
| Package | WP-09 — Evaluation and triage |
| Status | Open · assignment TBD |
| Target | Jan 14, 2027 |
| Lead | AI |
| Reviewer | Backend |
| Lead effort | 4h |
| References | RQ-5, RQ-9, RQ-10 · SC-3 |
| Test coverage | T-4, T-8, T-10, T-20 |

## Prerequisites

- [39 · WP-09-03](task_39.md) — Prepare human ratings
- [36 · WP-08-04](task_36.md) — Qualify integrated build
- [18 · WP-04-04](task_18.md) — Review question sources

## Completion checklist

- [ ] Report dimension errors, missing ratings, grounding and follow-up results using the frozen evaluation set.

**Package milestone.** Execute the measurement plan, review student outcomes, agree thresholds, and assign defects. Begin recruitment at kick-off and prepare fixtures by Jan 8.

## Verification

Use these cases for traceability. For preparatory work, attach the relevant fixture or decision and defer full execution until integration.

### T-4

Generate questions for three fictional letters and compare each personalized claim with its source. Supply an invalid evidence sentence.

**Expected result** — Every personal claim is supported. Reject or replace invalid items. No invented experience reaches the student.

### T-8

Omit situation, action, and result separately. Try a complete answer and an answer to a follow-up. Inspect 20 generated follow-ups.

**Expected result** — Each follows the last confirmed answer, is labeled, neutral and hint-free. Respect D-05 trigger and cap. No recursive loop.

### T-10

Open each evaluated answer, rescore the same record three times, and include a missing evaluation and a tie.

**Expected result** — Verify strengths, suggestions, supporting quotes, dimensions, summary, practice notice, and D-06 aggregation. Check repeatability under SC-3.

### T-20

Run the measurement campaign below with pinned versions and record resource use.

**Expected result** — Report each metric with its denominator. Compare with approved limits. Unresolved acceptance remains TBD.

## Evidence and review

- [ ] Link the deliverable or commit and record the build or fixture used.
- [ ] Record observed results, exceptions, and linked defects without personal data.
- [ ] Obtain peer review and update the backlog. A documented failed test still requires release follow-up.

## Dependent tasks

- [45 · WP-09-09](task_45.md) — Triage release gaps
