# Task 13 — Add approved imports [D-04]

[Task index](README.md) · [Original backlog](task_00.md) · [Development plan](dev_plan.md) · [Test plan](test_plan.md)

| Field | Planned value |
|---|---|
| ID | WP-03-04 |
| Package | WP-03 — Browser interface |
| Status | Open · assignment TBD |
| Target | Jan 8, 2027 |
| Lead | Frontend |
| Reviewer | Backend |
| Lead effort | 4h |
| References | RQ-4 · FR-4 |
| Test coverage | T-5 |

## Prerequisites

- [10 · WP-03-01](task_10.md) — Build setup form

**Scope condition.** D-04 must approve each import format and limit. Record N/A for excluded cases.

## Completion checklist

- [ ] Show editable extracted text.
- [ ] Reject textless, unsupported and oversized files without replacing input.
- [ ] Record boundary checks.

**Package milestone.** Connect setup, preparation, question, answer, review, scoring, and report states. Reject empty input, preserve progress on language change, and restart cleanly. Use fixtures until adapters are ready.

## Verification

Use these cases for traceability. For preparatory work, attach the relevant fixture or decision and defer full execution until integration.

### T-5

If D-04 permits imports, edit each allowed format. Try the exact limit, one byte over, unsupported and textless files.

**Expected result** — Accept valid boundary files. Use reviewed edits. Explain rejection without overwriting prior input.

## Evidence and review

- [ ] Link the deliverable or commit and record the build or fixture used.
- [ ] Record observed results, exceptions, and linked defects without personal data.
- [ ] Obtain peer review and update the backlog. A documented failed test still requires release follow-up.

## Dependent tasks

No direct successors in the original backlog.
