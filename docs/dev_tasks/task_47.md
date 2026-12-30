# Task 47 — Reproduce candidate

[Task index](README.md) · [Original backlog](task_00.md) · [Development plan](dev_plan.md) · [Test plan](test_plan.md)

| Field | Planned value |
|---|---|
| ID | WP-10-02 |
| Package | WP-10 — Release preparation |
| Status | Open · assignment TBD |
| Target | Jan 19, 2027 |
| Lead | Integration and delivery |
| Reviewer | Speech |
| Lead effort | 4h |
| References | RQ-12, RQ-15 · S-42 |
| Test coverage | T-18, T-19 |

## Prerequisites

- [46 · WP-10-01](task_46.md) — Resolve release blockers

## Completion checklist

- [ ] Verify clean installation, dependency versions, missing-tool startup, rollback and restored offline flow.

**Package milestone.** Reproduce installation, retest fixes, exercise rollback, and package the reviewed build, demonstration script, and evidence for rehearsal.

## Verification

Use these cases for traceability. For preparatory work, attach the relevant fixture or decision and defer full execution until integration.

### T-18

Install from the manifest on a clean target. Stop a required tool, restart, restore the tool, and retry offline.

**Expected result** — Identify missing dependency and block unsafe startup. Recovery enables a fresh offline session.

### T-19

Change one translation and model setting via configuration. Restore the known working versions.

**Expected result** — Changes take effect without source edits. Rollback restores the original configuration and smoke flow.

## Evidence and review

- [ ] Link the deliverable or commit and record the build or fixture used.
- [ ] Record observed results, exceptions, and linked defects without personal data.
- [ ] Obtain peer review and update the backlog. A documented failed test still requires release follow-up.

## Dependent tasks

- [48 · WP-10-03](task_48.md) — Coordinate full regression
- [49 · WP-10-04](task_49.md) — Record offline demonstration runs
