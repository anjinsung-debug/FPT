# AI Interview Simulator — Test Plan

**Release 1 · Draft v0.1 · 2026-12-30**  
[Development plan](dev_plan.md) · [Delivery backlog](task_00.md)

## 1. Objective and scope

Demonstrate that a student can complete an offline spoken interview, correct an attempt, and receive grounded feedback without leaking session content. This plan specifies work to perform. No test has been reported as passed.

The baseline is the BRD (SC-1–SC-5), Requirements v0.2 (RQ-1–RQ-15), SRS v0.2 (T-1–T-20), SRD v0.2, and the proposed 4+1 architecture. Use the SRS IDs below for test reports and the backlog for assignments. Only approved release features count toward acceptance.

**Decision rules.** Record the build's language coverage and feedback policy (D-01, D-02), typed fallback and editing (D-03), imports (D-04), question rules (D-05), scoring (D-06), retention (D-07), exclusions (D-08), and environment and limits (D-09). Keep unresolved variants TBD. Exercise the approved branches and document any N/A decision. A typed development harness cannot establish spoken readiness. Accounts, saved history, webcam analysis, avatars, and hiring predictions are proposed exclusions. Neon remains optional. Shared content must be available offline.

## 2. Test stages and entry conditions

| Target | Owner | Entry | Required evidence |
|---|---|---|---|
| Dec 30–Jan 4 | Integration | Candidate hardware and setup instructions | Dependency checks, versions, gaps, and reproducible examples |
| Jan 6 | Frontend + backend | Runnable typed harness | Unit and UI results for transitions, validation, reset, duplicate events, and exit |
| Jan 8–11 | AI + speech | Local adapters, fictional letters, and reference audio | Integration checks for evidence, replay, retries, transcription, and follow-ups |
| Jan 13 | Integration | Complete local build with real speech and inference | End-to-end, privacy, interruption, and offline results. Resolve blockers before student use. |
| Jan 14–15 | QA + product | Stable build and approved trial materials | Student observations, baseline measurements, threshold decisions, and defect priorities |
| Jan 18–20 | QA + integration | Versioned candidate and clean install target | Regression matrix, fix verification, offline runs, and rollback evidence |
| Jan 21–22 | Integration | Reviewed candidate | Rehearsal smoke test, known limitations, and presentation decision |

QA and product are shared duties within the five-person team. The implementer supplies automated checks and a peer verifies the integrated behavior. Named reviewers and release approver are TBD.

## 3. Environment and fixtures

- Pin the commit, OS, laptop, browser builds, model and voice versions, language settings, content revision, and rubric. Record CPU, RAM, accelerator, and disk capacity. Specific versions and resource limits are TBD.
- Use deterministic adapters for unit and failure-path checks. Use installed local tools for acceptance. Test Chrome and Edge, desktop and 375 px layouts, keyboard input, and working and denied microphone access.
- Prepare fictional application letters, job files, malformed model responses, known evidence snippets, mock failures, valid and invalid upload samples if approved, and labeled reference recordings. Keep test fixtures separate from live session memory.
- Run automated state, schema, and fixture checks on each affected change. Recheck integrated voice and UI paths after adapter changes. Use human review for semantic relevance, language quality, and usefulness. Record evidence without identifiable application content or student audio.

## 4. Acceptance case register

Run each case on a fresh session unless its steps require retained state. Record distinct results by variant. WP numbers identify contributing packages.

| Case | WP | Procedure | Observable result |
|---|---|---|---|
| T-1 | 05, 08, 10 | Start with a fictional letter in each target language. Complete every prompt by voice and replay one. | Approved question count and mix, correct audio and transcript language, visible timer, review, and report in the agreed language. |
| T-2 | 03 | Switch display languages before start, during review, and on the report. | UI changes without losing input, answers, or position. Interview language stays fixed. Check feedback against D-02. |
| T-3 | 03, 04 | Use one letter with all three jobs. Add a fourth job file without a code change. | Relevant topics change with the selection. The additional job completes the flow. |
| T-4 | 04 | Generate questions for three fictional letters and compare each personalized claim with its source. Supply an invalid evidence sentence. | Every personal claim is supported. Reject or replace invalid items. No invented experience reaches the student. |
| T-5 | 03 | If D-04 permits imports, edit each allowed format. Try the exact limit, one byte over, unsupported and textless files. | Accept valid boundary files. Use reviewed edits. Explain rejection without overwriting prior input. |
| T-6 | 03 | Submit an empty letter, then supply valid text. | Explain missing input and stay in setup until corrected. |
| T-7 | 05 | Check a working microphone, deny access, disconnect, submit silence, and simulate STT failure. | Show accurate status. Never score empty input. Offer retry and, if approved, complete a typed session. |
| T-8 | 06 | Omit situation, action, and result separately. Try a complete answer and an answer to a follow-up. Inspect 20 generated follow-ups. | Each follows the last confirmed answer, is labeled, neutral and hint-free. Respect D-05 trigger and cap. No recursive loop. |
| T-9 | 05, 07 | Replace an attempt and edit text if approved. Inject a fabricated evidence quote. | Only confirmed text drives questions and feedback. Suppress the false quote. |
| T-10 | 07 | Open each evaluated answer, rescore the same record three times, and include a missing evaluation and a tie. | Verify strengths, suggestions, supporting quotes, dimensions, summary, practice notice, and D-06 aggregation. Check repeatability under SC-3. |
| T-11 | 02, 07 | Cancel early exit, then confirm with zero and two confirmed answers in separate runs. | Cancel resumes. Zero returns to setup. Two produce a report containing only those two. |
| T-12 | 08 | Use synthetic marker text. Restart, close the page, and interrupt the service in separate sessions. Inspect memory, UI, logs, and temporary files. | Transcribed audio is released under the draft policy. No previous content appears after reset. Verify cleanup against D-07 including interrupted startup. |
| T-13 | 08, 10 | After installation, disconnect external networking before launch. Run a spoken interview and inspect application connections. | All required local components work through report. No external AI requests or personal transfers. If Neon is approved, verify the local snapshot. |
| T-14 | 08 | Observe waiting states. Inject malformed output twice per model operation, fail synthesis, and interrupt report creation. | Show current step. Retry malformed output once, then use a generic prompt, skip follow-up, or flag missing feedback. Keep text readable and preserve confirmed inputs for retry. |
| T-15 | 03 | Run setup through report in Chrome and Edge at desktop and 375 px widths using only a keyboard. | No horizontal overflow or inaccessible controls. Focus and next action remain apparent. |
| T-16 | 08 | Inspect local binding and origin rules. Use controlled invalid input and a harmless markup string. Check logs. | Reject invalid operations, render text literally, and keep private content out of diagnostics. |
| T-17 | 02, 08 | Double-submit an answer, interrupt inference, and deliver an old response after reset. | One confirmation only. Ignore stale output. Offer a safe next action. |
| T-18 | 01, 10 | Install from the manifest on a clean target. Stop a required tool, restart, restore the tool, and retry offline. | Identify missing dependency and block unsafe startup. Recovery enables a fresh offline session. |
| T-19 | 01, 10 | Change one translation and model setting via configuration. Restore the known working versions. | Changes take effect without source edits. Rollback restores the original configuration and smoke flow. |
| T-20 | 09 | Run the measurement campaign below with pinned versions and record resource use. | Report each metric with its denominator. Compare with approved limits. Unresolved acceptance remains TBD. |

## 5. Measurement campaign

Collect baselines before agreeing release limits. Freeze the rubric, sample IDs, normalization rules, and scoring configuration for comparisons. Repeat affected runs after changes and retain both results. These are proposed sample sizes and checks from the project documents.

| Measure | Method | Report |
|---|---|---|
| SC-1 · Offline completion | Run three full sessions on the demo laptop before rehearsal, one each in Korean, English, and Vietnamese. Document any D-01 scope exception. | Completed / attempted by language and first failed step. No simulated adapters. |
| SC-2 · Usefulness | Recruit at least five university students. Use fictional scenarios. Ask each to name one answer to improve and explain how. | Count specific revisions, summarize barriers to independent practice and unexpected questions, and record anonymized comments. |
| SC-3 · Scoring | Use 20–30 team-rated answers including strong, weak, and verbose low-content samples. Establish a human reference per dimension before viewing AI scores. | Mean absolute difference per dimension over rated pairs. Report missing scores separately. Proposed repeatability range across three runs is at most one point per dimension. |
| SC-4 · Speech | Use at least ten reference recordings per language. Fix case, punctuation, and spacing rules before comparison. | Character error rate = (substitutions + deletions + insertions) / reference characters. Also report questions retried due to recognition / spoken questions by language. |
| SC-5 · Grounding | Compare at least three fictional applications across equivalent language versions. Change job independently. | Count unsupported personal claims, rejected prompts, and correctly sourced prompts. Check semantic relevance manually. |
| T-20 · Runtime | Run ten full interviews on the selected laptop. Separate cold load, recognition, inference, playback preparation, report time, and student review time. | Report median and maximum processing time, failures, peak CPU and memory, accelerator use if applicable, and disk footprint. |

A recorded run can support multiple measures if it meets each protocol. Keep a unique run ID and do not count repeated observations as different participants. Until threshold approval, report the raw result and mark the decision TBD.

## 6. Defects, retest, and release decision

| Severity | Example | Action |
|---|---|---|
| Blocker | Personal data exposure, fabricated evidence shown as genuine, or failure of the agreed offline flow | Stop the affected trial, assign an owner, fix, and rerun the case plus the complete affected flow. |
| Major | Wrong language, missing confirmed answers, incorrect scoring, or inaccessible required controls | Fix before review or document an explicit scope decision and residual risk. |
| Minor | Cosmetic issue with no loss of functionality | Record reproduction and prioritize against available time. |

**Run record** — run ID, case and variant, build, environment, fixture ID, reviewer, expected result, actual result, status, sanitized evidence, and linked defect. Use Not run, Pass, Fail, Blocked, TBD, or N/A with a reason.  
**Defect record** — defect ID, severity, related task and case, steps, observed impact, owner, fix revision, retest result, and peer reviewer.

After any fix, rerun the failed variant and dependent cases. Changes to model, language assets, or rubric require the affected quality measurements again. Run the entire applicable suite on the final candidate. At rehearsal, verify offline startup, one full spoken path, a retry, report review, and clean reset.

**Proposed exit gate.** Every applicable case has evidence, no blocker remains, and required paths pass. Pending decisions stay visible. A blocked or TBD required case prevents a readiness claim. Record approved exclusions, threshold decisions, outstanding risks, reviewer, and exact build. If a blocker reappears, restore the last verified build and repeat affected checks before presenting.
