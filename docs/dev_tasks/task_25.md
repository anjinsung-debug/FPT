# Task 25 — Enforce follow-up policy

[Task index](README.md) · [Original backlog](task_00.md) · [Development plan](dev_plan.md) · [Test plan](test_plan.md)

| Field | Planned value |
|---|---|
| ID | WP-06-02 |
| Package | WP-06 — Follow-up questions |
| Status | Open · assignment TBD |
| Target | Jan 11, 2027 |
| Lead | Backend |
| Reviewer | AI |
| Lead effort | 3h |
| References | RQ-9 · FR-11 |
| Test coverage | T-8 |

## Prerequisites

- [24 · WP-06-01](task_24.md) — Classify missing details
- [07 · WP-02-02](task_07.md) — Protect answer commits

## Completion checklist

- [ ] Associate prompt with parent, apply D-05 cap and avoid recursion.
- [ ] Skip repeated malformed output.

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

- [26 · WP-06-03](task_26.md) — Show follow-up context
- [30 · WP-07-03](task_30.md) — Aggregate confirmed results
