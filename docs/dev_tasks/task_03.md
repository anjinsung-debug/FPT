# Task 03 — Benchmark candidate laptop

[Task index](README.md) · [Original backlog](task_00.md) · [Development plan](dev_plan.md) · [Test plan](test_plan.md)

| Field | Planned value |
|---|---|
| ID | WP-01-03 |
| Package | WP-01 — Project setup and environment |
| Status | Open · assignment TBD |
| Target | Jan 4, 2027 |
| Lead | Speech |
| Reviewer | Integration and delivery |
| Lead effort | 4h |
| References | RQ-1, RQ-12 · S-43 |
| Test coverage | T-18 |

## Prerequisites

- [02 · WP-01-02](task_02.md) — Bootstrap local runtime

## Completion checklist

- [ ] Probe three languages, model startup and voices.
- [ ] List missing assets and nominate hardware.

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

- [05 · WP-01-05](task_05.md) — Verify configuration recovery
- [16 · WP-04-02](task_16.md) — Connect local model adapter
- [19 · WP-05-01](task_19.md) — Synthesize and replay prompts
- [20 · WP-05-02](task_20.md) — Capture and transcribe
- [40 · WP-09-04](task_40.md) — Prepare speech set
