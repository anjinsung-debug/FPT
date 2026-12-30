# AI Interview Simulator — Task backlog 00

**Release 1 · Draft v0.1 · 2026-12-30**  
[Development plan](dev_plan.md) · [Test plan](test_plan.md)

## How to use this backlog

Each unchecked row is a proposed task, not a progress report. IDs follow WP-XX-NN. Start with WP-01-01 and WP-09-01. Work on fixtures can begin before the parent package integrates. Dates are target completion dates. December is 2026 and January is 2027. Dependencies take precedence over date order.

**People.** I = integration and delivery, F = frontend, B = backend, A = AI, S = speech. The first letter owns the outcome and the second reviews it. Individual assignments are TBD. QA and product duties rotate across the five roles. Hours are rough lead effort estimates, excluding peer time, waiting, and unexpected rework.

**Completion rule.** Assign the owner, confirm any relevant decision, implement the outcome, and attach a change reference or deliverable plus the named test evidence. Use a fixture where indicated and rerun the real path in WP-08 or WP-10. Record build ID, case, reviewer, and sanitized result. A verification task can finish with documented defects. A failing required test still blocks acceptance.

**Conditional work.** Keep D-03 and D-04 branches blocked until decided. An approved exclusion is N/A with a reason. If approved, include WP-03-04 and WP-05-04 as additional prerequisites for WP-08-04 and rerun T-5, T-7 and T-9 as applicable. Resolve D-01–D-09 in the shared decision log. Neon is not a prerequisite. If adopted, add a content snapshot and disconnected-start check before integration.

## Workload summary

| Package | Tasks | Lead hours | Integration checkpoint |
|---|---:|---:|---|
| WP-01 · Project setup and environment | 5 | 17 | Jan 4 |
| WP-02 · Session controller | 4 | 12 | Jan 6 |
| WP-03 · Browser interface | 5 | 18 | Jan 6 |
| WP-04 · Question generation | 4 | 14 | Jan 8 |
| WP-05 · Speech and review | 5 | 17 | Jan 8 |
| WP-06 · Follow-up questions | 4 | 12 | Jan 11 |
| WP-07 · Feedback and report | 5 | 17 | Jan 13 |
| WP-08 · Integration and recovery | 4 | 15 | Jan 13 |
| WP-09 · Evaluation and triage | 9 | 32 | Jan 15 |
| WP-10 · Release preparation | 7 | 23 | Jan 20 |
| **Total** | **52** | **177** | Rehearsal Jan 21 · presentation Jan 22 |

Checkpoints refer to the core integration milestone. Later conditional, regression, rehearsal, and presentation tasks remain under their original packages. Re-estimate after the first integrated run.

## WP-01 — Project setup and environment

| Task | Target | Lead / review · hours | Depends on | Outcome and completion evidence | Coverage |
|---|---|---|---|---|---|
| ☐ WP-01-01 | Dec 30 | I / F · 2h | None | **Open decision log.** Record D-01–D-09, Neon status, owners, program constraints and Jan 4/6 review dates. | RQ-12 · S-01 · T-13 |
| ☐ WP-01-02 | Jan 4 | I / S · 4h | WP-01-01 | **Bootstrap local runtime.** Pin dependencies and document one working launch, startup diagnostics and clean shutdown. | RQ-12, RQ-15 · S-42 · T-18 |
| ☐ WP-01-03 | Jan 4 | S / I · 4h | WP-01-02 | **Benchmark candidate laptop.** Probe three languages, model startup and voices. List missing assets and nominate hardware. | RQ-1, RQ-12 · S-43 · T-18 |
| ☐ WP-01-04 | Jan 4 | B / A · 4h | WP-01-01 | **Publish interface fixtures.** Version sample requests, valid results, malformed replies, operation IDs and expected error paths. | RQ-5, RQ-7, RQ-10 · S-10 · T-19 |
| ☐ WP-01-05 | Jan 4 | I / B · 3h | WP-01-02, WP-01-03 | **Verify configuration recovery.** Change a translation and model setting, restore them, and attach startup results. | RQ-12, RQ-15 · S-45 · T-18, T-19 |

## WP-02 — Session controller

| Task | Target | Lead / review · hours | Depends on | Outcome and completion evidence | Coverage |
|---|---|---|---|---|---|
| ☐ WP-02-01 | Jan 5 | B / F · 4h | WP-01-04 | **Implement session states.** Exercise setup through report with typed fixtures. Track current question and confirmed text separately. | RQ-7, RQ-11 · FR-20 · T-11 |
| ☐ WP-02-02 | Jan 5 | B / I · 3h | WP-02-01 | **Protect answer commits.** Unit checks reject duplicate submissions and late responses after reset. | RQ-7, RQ-13 · S-41 · T-17 |
| ☐ WP-02-03 | Jan 6 | B / F · 3h | WP-02-01 | **Implement early exit.** Cancel resumes. Zero answers return to setup. Two confirmed answers yield a partial report. | RQ-11, RQ-13 · FR-20 · T-11 |
| ☐ WP-02-04 | Jan 6 | B / I · 2h | WP-02-02, WP-02-03 | **Verify typed harness.** Record a fixture run with restart, early exit and stale events. Label simulated outputs explicitly. | RQ-8, RQ-11 · FR-16 · T-11, T-17 |

## WP-03 — Browser interface

| Task | Target | Lead / review · hours | Depends on | Outcome and completion evidence | Coverage |
|---|---|---|---|---|---|
| ☐ WP-03-01 | Jan 5 | F / B · 4h | WP-01-04 | **Build setup form.** Select job and languages, paste a letter, block empty input and preserve text on UI change. | RQ-1, RQ-2, RQ-3, RQ-4 · FR-1 · T-2, T-6 |
| ☐ WP-03-02 | Jan 6 | F / I · 4h | WP-03-01, WP-02-01 | **Connect seven UI states.** Show preparation, question number, review, scoring and report with visible next actions. Support restart. | RQ-2, RQ-14 · NFR-3 · T-2, T-14 |
| ☐ WP-03-03 | Jan 6 | I / F · 3h | WP-03-02, WP-02-04 | **Review typed demonstration.** Run setup through report by keyboard at both widths. Record language, empty-input and navigation results. | RQ-2, RQ-4, RQ-15 · NFR-5 · T-2, T-6, T-15 |
| ☐ WP-03-04 | Jan 8 | F / B · 4h | WP-03-01 | **Add approved imports [D-04].** Show editable extracted text. Reject textless, unsupported and oversized files without replacing input. Record boundary checks. | RQ-4 · FR-4 · T-5 |
| ☐ WP-03-05 | Jan 13 | F / S · 3h | WP-03-02, WP-05-03, WP-07-04 | **Verify integrated UI.** Exercise Chrome and Edge at desktop and 375 px. Verify focus, mixed-language behavior and report reset. | RQ-2, RQ-15 · NFR-4 · T-2, T-15 |

## WP-04 — Question generation

| Task | Target | Lead / review · hours | Depends on | Outcome and completion evidence | Coverage |
|---|---|---|---|---|---|
| ☐ WP-04-01 | Jan 5 | A / F · 3h | WP-01-04 | **Externalize job content.** Load three job profiles, common prompts and translations. Demonstrate a fourth job by adding a file. | RQ-3 · S-32 · T-3 |
| ☐ WP-04-02 | Jan 6 | A / B · 4h | WP-01-04, WP-01-03 | **Connect local model adapter.** Validate structured responses. Retry malformed output once and return a typed failure on repetition. | RQ-5 · S-10 · T-4, T-14 |
| ☐ WP-04-03 | Jan 7 | A / I · 4h | WP-04-01, WP-04-02 | **Generate grounded prompts.** Use reviewed letter and job. Check exact evidence and distinguish D-05 generic prompts from personal claims. | RQ-3, RQ-5 · S-12 · T-3, T-4 |
| ☐ WP-04-04 | Jan 8 | I / A · 3h | WP-04-03, WP-09-02 | **Review question sources.** Map personalized prompts to three letters and compare jobs. Record rejected and displayed unsupported claims separately. | RQ-3, RQ-5 · SC-5 · T-3, T-4 |

## WP-05 — Speech and review

| Task | Target | Lead / review · hours | Depends on | Outcome and completion evidence | Coverage |
|---|---|---|---|---|---|
| ☐ WP-05-01 | Jan 6 | S / F · 4h | WP-01-03, WP-01-04 | **Synthesize and replay prompts.** Use interview language and cache current audio. Replay without resynthesis. Show text on failure. | RQ-6 · S-22 · T-1 |
| ☐ WP-05-02 | Jan 7 | S / B · 4h | WP-01-03, WP-01-04 | **Capture and transcribe.** Check permission, expose recording time, force selected language and reject silence. Release transcribed audio. | RQ-7 · S-20 · T-7 |
| ☐ WP-05-03 | Jan 8 | F / S · 3h | WP-05-01, WP-05-02, WP-03-02 | **Connect review and retry.** Display transcript and allow re-recording. Only confirmed text reaches the controller. | RQ-6, RQ-7 · FR-15 · T-1, T-9 |
| ☐ WP-05-04 | Jan 8 | B / F · 3h | WP-05-02, WP-02-02 | **Support recovery options [D-03].** Enable typing and editing independently when approved. Skip STT for typed input and preserve the final text. | RQ-7, RQ-8 · FR-16 · T-7, T-9 |
| ☐ WP-05-05 | Jan 8 | S / I · 3h | WP-05-03 | **Test voice paths.** Log replay, denial, silence and replacement results. Track D-03 branches separately until approved. | RQ-6, RQ-7, RQ-8 · S-23 · T-1, T-7, T-9 |

## WP-06 — Follow-up questions

| Task | Target | Lead / review · hours | Depends on | Outcome and completion evidence | Coverage |
|---|---|---|---|---|---|
| ☐ WP-06-01 | Jan 8 | A / B · 4h | WP-04-03, WP-02-01 | **Classify missing details.** Return situation, action and result flags. Complete samples return no follow-up under the proposed rule. | RQ-9 · S-13 · T-8 |
| ☐ WP-06-02 | Jan 11 | B / A · 3h | WP-06-01, WP-02-02 | **Enforce follow-up policy.** Associate prompt with parent, apply D-05 cap and avoid recursion. Skip repeated malformed output. | RQ-9 · FR-11 · T-8 |
| ☐ WP-06-03 | Jan 11 | F / S · 2h | WP-06-02, WP-05-03 | **Show follow-up context.** Label follow-up, keep parent number and resume next main question. Demonstrate one spoken branch. | RQ-9 · FR-12 · T-8 |
| ☐ WP-06-04 | Jan 11 | A / I · 3h | WP-06-03 | **Inspect 20 follow-ups.** Record relevance, hints, judgments, missing-detail coverage, and complete-answer behavior. | RQ-9 · S-13 · T-8 |

## WP-07 — Feedback and report

| Task | Target | Lead / review · hours | Depends on | Outcome and completion evidence | Coverage |
|---|---|---|---|---|---|
| ☐ WP-07-01 | Jan 6 | I / A · 3h | WP-01-01 | **Draft rating anchors.** Document D-06 examples for 1, 3 and 5 on all four dimensions. Record unresolved aggregation rules. | RQ-10, RQ-11 · FR-18 · T-10 |
| ☐ WP-07-02 | Jan 11 | A / B · 4h | WP-07-01, WP-04-02 | **Implement scorer on fixtures.** Check ranges, evidence and improvement quotes. Suppress invented evidence and mark unavailable evaluations. | RQ-10 · S-15 · T-9, T-10 |
| ☐ WP-07-03 | Jan 12 | B / F · 4h | WP-07-02, WP-06-02, WP-02-03 | **Aggregate confirmed results.** Apply D-06 follow-up, tie and missing-score rules. Produce summary and revision priority where approved. | RQ-10, RQ-11 · FR-18 · T-10, T-11 |
| ☐ WP-07-04 | Jan 12 | F / B · 3h | WP-07-03, WP-03-02 | **Render report.** Show dimensions, answer details, strengths, suggestions and practice notice. Keep original evidence across language changes. | RQ-10, RQ-11 · FR-19 · T-10 |
| ☐ WP-07-05 | Jan 13 | A / I · 3h | WP-07-04, WP-06-04 | **Verify scoring flow.** Compare three scoring runs and check replaced answers, false quotes and partial reports. Record any TBD criteria. | RQ-10, RQ-11 · S-16 · T-9, T-10, T-11 |

## WP-08 — Integration and recovery

| Task | Target | Lead / review · hours | Depends on | Outcome and completion evidence | Coverage |
|---|---|---|---|---|---|
| ☐ WP-08-01 | Jan 8 | B / I · 4h | WP-02-02, WP-01-02 | **Restrict session data.** Validate origins and inputs. Remove content from logs. Cover reset, closure and interrupted cleanup under D-07. | RQ-12, RQ-13 · S-40 · T-12, T-16 |
| ☐ WP-08-02 | Jan 11 | S / B · 3h | WP-05-03, WP-04-02 | **Instrument processing stages.** Separate user review, model load, STT, inference, TTS and reporting times without recording personal content. | RQ-14 · S-30 · T-14 |
| ☐ WP-08-03 | Jan 12 | I / B · 4h | WP-08-01, WP-08-02 | **Exercise recovery cases.** Inject malformed output, stale events and interruptions. Inspect logs and temporary files. Record any residual data. | RQ-12, RQ-13, RQ-14 · S-46 · T-12, T-14, T-16, T-17 |
| ☐ WP-08-04 | Jan 13 | I / S · 4h | WP-03-05, WP-04-04, WP-05-05, WP-07-05, WP-08-03 | **Qualify integrated build.** Run offline with real adapters, rerun recovery cases and verify clean restart. Block student trials if privacy or safety checks fail. | RQ-12, RQ-13, RQ-14 · S-01 · T-1, T-12, T-13, T-14, T-16, T-17 |

## WP-09 — Evaluation and triage

| Task | Target | Lead / review · hours | Depends on | Outcome and completion evidence | Coverage |
|---|---|---|---|---|---|
| ☐ WP-09-01 | Dec 30 | F / I · 2h | None | **Plan student trial.** Prepare fictional scenario, feedback questions and recruitment plan for at least five students. Confirm availability before Jan 13. | RQ-10 · SC-2 · T-20 |
| ☐ WP-09-02 | Jan 6 | F / A · 3h | WP-01-01 | **Prepare grounding fixtures.** Create three fictional letters, equivalent language versions, expected evidence and role comparisons. | RQ-3, RQ-5 · SC-5 · T-4, T-20 |
| ☐ WP-09-03 | Jan 8 | I / A · 4h | WP-07-01 | **Prepare human ratings.** Collect 20–30 varied answers. Coordinate peer ratings and freeze reference scores before AI comparison. | RQ-10, RQ-11 · SC-3 · T-10, T-20 |
| ☐ WP-09-04 | Jan 8 | S / F · 4h | WP-01-03 | **Prepare speech set.** Collect at least ten reference recordings per language and document normalization and handling rules. | RQ-7 · SC-4 · T-7, T-20 |
| ☐ WP-09-05 | Jan 14 | F / I · 4h | WP-09-01, WP-08-04 | **Run student sessions.** Record anonymized counts of students identifying an answer and specific revision. Summarize usability barriers. | RQ-10, RQ-11 · SC-2 · T-20 |
| ☐ WP-09-06 | Jan 14 | A / B · 4h | WP-09-03, WP-08-04, WP-04-04 | **Measure AI output quality.** Report dimension errors, missing ratings, grounding and follow-up results using the frozen evaluation set. | RQ-5, RQ-9, RQ-10 · SC-3 · T-4, T-8, T-10, T-20 |
| ☐ WP-09-07 | Jan 14 | S / F · 4h | WP-09-04, WP-08-04 | **Measure recognition quality.** Report character errors, reference lengths and retry counts by language. | RQ-7 · SC-4 · T-7, T-20 |
| ☐ WP-09-08 | Jan 15 | I / S · 5h | WP-08-04 | **Profile ten full sessions.** Capture stage timings, failures and peak resource use on the presentation laptop. Propose D-09 limits. | RQ-14 · S-44 · T-14, T-20 |
| ☐ WP-09-09 | Jan 15 | I / B · 2h | WP-09-05, WP-09-06, WP-09-07, WP-09-08 | **Triage release gaps.** Record mentor feedback, threshold decisions, defects, owners and retest scope. Flag blockers before stabilization. | RQ-10, RQ-14 · D-09 · T-20 |

## WP-10 — Release preparation

| Task | Target | Lead / review · hours | Depends on | Outcome and completion evidence | Coverage |
|---|---|---|---|---|---|
| ☐ WP-10-01 | Jan 18 | B / I · 4h | WP-09-09 | **Resolve release blockers.** Assign each defect to its component owner. Attach linked fix and peer retest evidence or record a blocked release. | RQ-12, RQ-13 · S-41 · T-12, T-16, T-17 |
| ☐ WP-10-02 | Jan 19 | I / S · 4h | WP-10-01 | **Reproduce candidate.** Verify clean installation, dependency versions, missing-tool startup, rollback and restored offline flow. | RQ-12, RQ-15 · S-42 · T-18, T-19 |
| ☐ WP-10-03 | Jan 20 | F / I · 5h | WP-10-02 | **Coordinate full regression.** Distribute all applicable T-1–T-20 variants across peers. Attach results, fix retests and explicit exceptions to the exact build. | RQ-1, RQ-15 · FR-2 · T-1, T-15 |
| ☐ WP-10-04 | Jan 20 | S / A · 3h | WP-10-02 | **Record offline demonstration runs.** Complete three disconnected sessions across the target languages. Log interruptions and approved scope exceptions. | RQ-1, RQ-12 · SC-1 · T-1, T-13 |
| ☐ WP-10-05 | Jan 20 | I / F · 3h | WP-10-03, WP-10-04 | **Package release evidence.** Bundle build, manifest, content, rollback guide, fictional demo, reviewed test matrix and document changes. Record readiness decision. | RQ-11, RQ-12 · S-01 · T-13, T-18 |
| ☐ WP-10-06 | Jan 21 | I / B · 2h | WP-10-05 | **Rehearse on selected laptop.** Run the smoke path with retry and reset. If blocked, restore last verified build and rerun affected checks. | RQ-7, RQ-11 · SC-1 · T-1, T-9, T-13 |
| ☐ WP-10-07 | Jan 22 | I / F · 2h | WP-10-06 | **Present and hand over.** Demonstrate the reviewed build. Deliver agreed materials, limitations and outstanding decisions. | RQ-11 · SC-2 · T-1 |

## Review handoff

At each checkpoint, list finished IDs, blocked decisions, failed cases, and the next unblocked IDs. For any newly discovered defect, create a linked follow-up under the responsible WP, assign severity using the test plan, and record a retest. Never attach student recordings, real application letters, or credentials to issues.
