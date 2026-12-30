# AI Interview Simulator — Development Plan

**Release 1 · Draft v0.1 · 2026-12-30 · Five-person team**  
**Rehearsal** 2027-01-21 · **Final presentation** 2027-01-22

## 1. Release outcome

A student pastes a cover letter, chooses a job and interview language, completes a spoken interview on one laptop, and uses the report to identify an answer to improve. The student can replay a prompt, replace an attempt before confirmation, and respond to a relevant follow-up. The final demonstration should work with the internet disconnected.

Build the complete session first using text and predictable sample responses. Connect local generation and speech through replaceable adapters, then measure the integrated product on the presentation laptop. The typed prototype lets the team test the flow while microphone fallback remains undecided.

**Planning status.** Program events come from the BRD. Delivery targets, roles, package boundaries, and decision dates are proposed. Implementation progress and test results are unknown. TBD means team agreement or measurement is pending.

## 2. Milestones and review evidence

| Date | Review | Evidence to bring |
|---|---|---|
| 2026-12-30 | Kick-off | Confirm evaluation criteria, required technologies, FPT materials, submission format, role owners, and trial recruitment. |
| 2027-01-04 | Mentor training | Show the setup flow and sample data contracts. Bring initial laptop, model, and language checks. |
| 2027-01-06 | Supervisor review | Demonstrate a typed session from setup to report. Label any simulated output. Present the draft rubric and scope decisions. |
| 2027-01-08 | Mentor review | Demonstrate playback, recording, transcription, retry, and confirmation. Bring the evaluation set and first grounded questions. |
| 2027-01-11 | Mentor training | Show one integrated spoken question and follow-up. Review failures, timing, and evidence quality. |
| 2027-01-13 | Supervisor review | Run a complete spoken session with local inference, follow-ups, verified feedback, and report. Freeze the feature set for trials. |
| 2027-01-15 | Mentor review | Present student observations, scoring and speech measurements, proposed thresholds, and a prioritized defect list. |
| 2027-01-18 to 20 | Internal stabilization | Fix blockers, rerun affected tests, install on the target machine, and record offline demonstration runs. |
| 2027-01-21 | Rehearsal | Rehearse on the approved build. Verify the recovery procedure and disclose any unresolved limitations. |
| 2027-01-22 | Final presentation | Demonstrate the reviewed build and deliver agreed materials with the test summary. |

## 3. Scope and decision register

Record the selected option, reviewer, date, and affected packages in the decision log. A working assumption permits prototyping. Approval remains TBD until recorded. If a decision slips, continue with fixtures where possible and flag the affected acceptance tests.

| Decision | Working plan and question to resolve | Proposed checkpoint | Packages |
|---|---|---|---|
| D-01 | Trial Korean, English, and Vietnamese. Confirm Vietnamese coverage after voice and language review. | Jan 6, verify Jan 8 | WP-01, WP-03, WP-05 |
| D-02 | Lock interview language at start. Switch UI text independently. Select interview-language or display-language feedback after a mixed-language trial. | Jan 6 | WP-03, WP-07 |
| D-03 | Decide typed microphone fallback and transcript editing separately. Always support re-recording. | Jan 6 | WP-02, WP-05 |
| D-04 | Start with paste. Decide TXT, PDF, DOCX, the proposed 5 MB cap, text length, scanned files, and HWP. | Jan 6 | WP-03 |
| D-05 | Trial five main questions and at most one follow-up per main answer. Confirm generic prompt rules, evidence requirements, and answer timing. | Jan 6 | WP-02, WP-04, WP-06 |
| D-06 | Draft 1–5 anchors for relevance, specificity, logic, and job fit. Decide follow-up aggregation, ties, missing scores, and revision priority. | Jan 6, calibrate Jan 15 | WP-07, WP-09 |
| D-07 | Default to in-memory session data. Confirm temporary file exceptions, page closure detection, and cleanup deadline. | Jan 6 | WP-02, WP-08 |
| D-08 | Propose deferring accounts, saved history, webcam analysis, animated interviewer expressions, and hiring predictions. | Jan 6 | WP-01, WP-03 |
| D-09 | Choose the demo laptop, UI approach, runtime, model sizes, voices, supported OS, and build priorities. Set performance limits after measurement. | Jan 4–6, limits Jan 15 | WP-01, WP-09, WP-10 |

**Database decision — TBD.** The SRD proposes no database. Keep versioned job files, common questions, translations, and rubrics usable locally. If Neon is adopted for shared content, export a validated local snapshot before the demo and test disconnected startup. Keep personal inputs, audio, transcripts, scores, and credentials out of shared content. A live database dependency would require a scope review of offline operation, privacy, and deployment before implementation.

## 4. Work packages

Each WP is a parent for future tasks. Dependencies below gate integration. Teams can develop in parallel against agreed examples before dependencies are complete.

| ID / integration target | Lead role | Depends on | Deliverable and exit condition |
|---|---|---|---|
| WP-01 · Jan 4 | Integration | None | Establish the runnable project, environment manifest, interface examples, and local tool checks. Record language and hardware gaps and nominate a demo laptop. |
| WP-02 · Jan 6 | Backend | WP-01 | Implement session transitions and a typed test path. A sample session reaches a report. Duplicate submissions create one confirmed answer. Early exit works with zero or two answers. |
| WP-03 · Jan 6 | Frontend | WP-01, WP-02 | Connect setup, preparation, question, answer, review, scoring, and report states. Reject empty input, preserve progress on language change, and restart cleanly. Use fixtures until adapters are ready. |
| WP-04 · Jan 8 | AI | WP-01 | Load role files for IT development, marketing, and sales and customer service. Generate role-specific questions from three test letters, validate source sentences, and demonstrate a fourth role without code edits. |
| WP-05 · Jan 8 | Speech | WP-01, WP-03 | Connect local TTS and STT. Show recording time, reuse replay audio, review transcripts, and handle silence, denial, and failed playback. Confirm only the selected attempt. |
| WP-06 · Jan 11 | AI | WP-02, WP-04 | Detect missing situation, personal action, or result in confirmed text. Ask one relevant neutral question under the draft cap. Skip complete answers and prevent recursive follow-ups. |
| WP-07 · Jan 13 | Backend + AI | WP-02, WP-04, WP-06 | Replace report fixtures with validated scores, quoted evidence, strengths, improvements, and summary. Reject invented quotes. Handle missing evaluations and label scores as practice guidance. |
| WP-08 · Jan 13 | Integration | WP-03, WP-05, WP-07 | Connect the complete offline session, including reset and recovery. Verify no external AI transfer, no content in logs, and cleanup after reset, closure, or interruption. |
| WP-09 · Jan 15 | QA + product | WP-08 for final runs | Execute the measurement plan, review student outcomes, agree thresholds, and assign defects. Begin recruitment at kick-off and prepare fixtures by Jan 8. |
| WP-10 · Jan 20 | Integration + QA | WP-09 | Reproduce installation, retest fixes, exercise rollback, and package the reviewed build, demonstration script, and evidence for rehearsal. |

**Proposed allocation.** Assign one team member each to frontend, backend, AI, speech, and integration. The integration lead coordinates delivery. Pair the frontend and speech owners for student trials and the backend and AI owners for rubric calibration. Rotate peer testing so each package has a reviewer. Named owners and availability are TBD.

**Critical path.** WP-01 enables the session and model tracks. WP-06 needs both tracks, then WP-07 and WP-08 join scoring and speech. Reserve Jan 12–13 for integration. Start scoring against saved fictional examples before WP-06 is finished. If time runs short, defer unapproved imports and UI enhancements first. Escalate any change to approved language or speech coverage.

## 5. Integration rules

- **Browser and controller.** Agree on sample requests and responses for setup, current question, playback, submission, review, confirmation, early exit, report, and reset. Include session and operation identifiers. Ignore stale responses. Transport and endpoint names are TBD.
- **State.** Setup → preparation → question → answer → review → next eligible question or scoring → report. Retrying stays on the same question. A confirmed early exit scores completed answers only. With none, return to setup.
- **Model.** Validate structured output and exact evidence before display. Retry malformed output once. On repeated failure, substitute an approved common prompt, skip a follow-up, or flag feedback as unavailable. Preserve recoverable inputs for manual retry.
- **Speech.** Pass the selected interview language explicitly. Discard transcribed audio under the proposed retention policy. Keep questions readable on playback failure. Distinguish missing runtime dependencies from denied device permission.
- **Deployment.** Evaluate the existing HTML UI with Python/FastAPI versus a Streamlit rebuild. Trial Ollama with Qwen2.5:7B, faster-whisper, and Piper or installed voices. These are candidates. Measure cold start separately from inference and record exact versions.

## 6. Requirements and test coverage

The table assigns primary verification responsibility. Repeat integration checks on the release candidate. Use the SRS for pass conditions and the SRD for system checks.

| Package | Release requirements | SRS tests | Evidence |
|---|---|---|---|
| WP-01 | RQ-12, RQ-15 | T-18, T-19 | Startup and configuration checks |
| WP-02 | RQ-7, RQ-8, RQ-11, RQ-13 | T-11, T-17 | Transition and duplicate-submission results |
| WP-03 | RQ-1, RQ-2, RQ-3, RQ-4, RQ-14, RQ-15 | T-2, T-5, T-6, T-15 | Language switching, input cases, keyboard and 375 px checks in Chrome and Edge |
| WP-04 | RQ-3, RQ-5 | T-3, T-4 | Question-to-source comparisons |
| WP-05 | RQ-6, RQ-7, RQ-8 | T-1, T-7, T-9 | Playback, retry, and approved fallback results |
| WP-06 | RQ-9 | T-8 | Missing-detail cases and 20 reviewed follow-ups |
| WP-07 | RQ-10, RQ-11 | T-9, T-10, T-11 | Evidence, score stability, and early-exit reports |
| WP-08 | RQ-12, RQ-13, RQ-14 | T-12, T-13, T-14, T-16, T-17 | Offline, logging, cleanup, failure, and isolation checks |
| WP-09 | RQ-1, RQ-5, RQ-7, RQ-10, RQ-14 | T-20 | Metrics by language, dimension, and processing stage |
| WP-10 | RQ-12, RQ-15 | T-1, T-13, T-18, T-19 | Clean install, rollback, full regression record, and demonstration run |

### Evaluation plan

| Measure | Sample and method | Decision supported |
|---|---|---|
| SC-1 · Completion | Before rehearsal, run three complete offline interviews on the presentation computer, one per target language. Record interruptions and any scope exception. | Demonstration readiness |
| SC-2 · Student value | Have at least five students try the product. Ask each to identify an answer to revise and explain the change. | Feedback usefulness |
| SC-3 · Scoring | Team members rate 20–30 varied answers. Compare mean absolute differences by dimension. Repeat the same interview three times and check the proposed maximum one-point range. | Rubric and model settings |
| SC-4 · Speech | Use at least ten reference recordings per language. Record character error rate and retry frequency separately. | Voice quality and fallback policy |
| SC-5 · Grounding | Compare at least three fictional letters and equivalent language versions. Vary the job independently. Inspect unsupported claims and rejected evidence. | Prompt quality and release scope |
| Runtime | Run ten full interviews on the selected laptop. Separate speech recognition, generation, synthesis, student review, and report times. Record peak memory and compute use. | Resource and latency targets |

Use fictional fixtures for repeatable tests. Keep evaluation records separate from live session data. Record build, device, model versions, expected and actual outcomes, and anonymized failure notes. Thresholds remain TBD until reviewed. A measurement alone does not constitute a pass.

## 7. Release and task handoff

**Release review.** Mark each applicable test pass, fail, or TBD. Use N/A only for an approved exclusion. Treat exposure of personal data, fabricated evidence shown as genuine, or inability to complete the agreed offline flow as proposed release blockers. Retest affected paths after each fix. Record unresolved risks and the approval decision before the final presentation.

**Deliverables.** Prepare a versioned build, installation and rollback instructions, local content bundle, configuration manifest, test matrix, evaluation summary, fictional demo letter, and presentation script. Update the requirements and architecture views if approved decisions change the design. Additional program submissions are TBD.

**Next planning step.** Create child tasks under each WP after the relevant decision is recorded. Keep one observable outcome per task and split implementation, integration, and verification where different people own them. Use the following fields when creating the backlog.

| Field | Convention |
|---|---|
| Identifier | WP-XX-NN, with a stable parent package |
| Outcome | One observable behavior or deliverable |
| References | RQ, FR or NFR, system requirement, decision, and test IDs as applicable |
| Dependencies | Blocking task IDs and fixture availability |
| Delivery | Named owner, reviewer, estimate, and milestone |
| Completion | Expected behavior, failure case, evidence location, and review result |

## 8. Source documents

- AI-Interview-Simulator-BRD.md — business outcomes, program dates, proposed milestones, and SC-1 through SC-5.
- AIS-Requirements-v0.2.md — release checklist and D-01 through D-09.
- AIS-SRS-v0.2.md — behavior, quality requirements, and T-1 through T-20.
- AIS-SRD-v0.2.md — local architecture, data contracts, system checks, and deployment.
- AIS-4plus1.md — domain objects, message order, component responsibilities, deployment, and student scenarios.
