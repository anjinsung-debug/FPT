# Task 02 — Bootstrap local runtime

[Task index](README.md) · [Original backlog](task_00.md) · [Development plan](dev_plan.md) · [Test plan](test_plan.md)

| Field | Planned value |
|---|---|
| ID | WP-01-02 |
| Package | WP-01 — Project setup and environment |
| Status | Open · assignment TBD |
| Target | Jan 4, 2027 |
| Lead | Integration and delivery |
| Reviewer | Speech |
| Lead effort | 4h |
| References | RQ-12, RQ-15 · S-42 |
| Test coverage | T-18 |

## Prerequisites

- [01 · WP-01-01](task_01.md) — Open decision log

## Completion checklist

- [ ] Pin dependencies and document one working launch, startup diagnostics and clean shutdown.

**Package milestone.** Establish the runnable project, environment manifest, interface examples, and local tool checks. Record language and hardware gaps and nominate a demo laptop.

## Verification

Use these cases for traceability. For preparatory work, attach the relevant fixture or decision and defer full execution until integration.

### T-18

Install from the manifest on a clean target. Stop a required tool, restart, restore the tool, and retry offline.

**Expected result** — Identify missing dependency and block unsafe startup. Recovery enables a fresh offline session.

## Evidence and review

- [ ] Link the deliverable or commit and record the build or fixture used.
- [ ] Record observed results, exceptions, and linked defects without personal data.
- [ ] Obtain peer review and update the backlog. A documented failed test still requires release follow-up.

## Dependent tasks

- [03 · WP-01-03](task_03.md) — Benchmark candidate laptop
- [05 · WP-01-05](task_05.md) — Verify configuration recovery
- [33 · WP-08-01](task_33.md) — Restrict session data
