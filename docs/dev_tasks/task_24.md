# Task 24 — Classify missing details

[Task index](README.md) · [Original backlog](task_00.md) · [Development plan](dev_plan.md) · [Test plan](test_plan.md)

| Field | Planned value |
|---|---|
| ID | WP-06-01 |
| Package | WP-06 — Follow-up questions |
| Status | Open · assignment TBD |
| Target | Jan 8, 2027 |
| Lead | AI |
| Reviewer | Backend |
| Lead effort | 4h |
| References | RQ-9 · S-13 |
| Test coverage | T-8 |

## Prerequisites

- [17 · WP-04-03](task_17.md) — Generate grounded prompts
- [06 · WP-02-01](task_06.md) — Implement session states

## Completion checklist

- [ ] Return situation, action and result flags.
- [ ] Complete samples return no follow-up under the proposed rule.

**Package milestone.** Detect missing situation, personal action, or result in confirmed text. Ask one relevant neutral question under the draft cap. Skip complete answers and prevent recursive follow-ups.

## Verification

Use these cases for traceability. For preparatory work, attach the relevant fixture or decision and defer full execution until integration.

### T-8

Omit situation, action, and result separately. Try a complete answer and an answer to a follow-up. Inspect 20 generated follow-ups.

**Expected result** — Each follows the last confirmed answer, is labeled, neutral and hint-free. Respect D-05 trigger and cap. No recursive loop.

## Evidence and review

- [ ] Link the deliverable or commit and record the build or fixture used.
- [ ] Record observed results, exceptions, and linked defects without personal data.
- [ ] Obtain peer review and update the backlog. A documented failed test still requires release follow-up.

## Dependent tasks

- [25 · WP-06-02](task_25.md) — Enforce follow-up policy
