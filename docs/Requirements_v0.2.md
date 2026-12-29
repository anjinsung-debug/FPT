# AI Interview Simulator — Release Requirements

**First release · Review draft · 2026-12-30**  
[Software behavior and tests](AIS-SRS-v0.2.md) · [System requirements and measurements](AIS-SRD-v0.2.md)


## Document control

| Field | Value |
|---|---|
| Project | AI Interview Simulator |
| Document ID | AIS-REQ-001 |
| Version and status | 0.2 · Review draft |
| Created / revised | 2026-12-30 / 2026-12-30 |
| Responsible team | AI Interview Simulator project team |
| Named author / reviewer / approver | TBD / TBD / TBD |
| Approval date | TBD |

### Revision history

| Version | Date | Change |
|---|---|---|
| 0.1 | 2026-12-30 | Original consolidated draft, version label assigned for this history. |
| 0.2 | 2026-12-30 | Expanded scope, dependencies, verification, and traceability. Preserved original identifiers. |

**Reading convention.** TBD means a decision, value, or approval is pending. All draft, proposed, candidate, optional, or open items have status **TBD**, including any example values. N/A means outside the stated scope. New controls and test criteria are proposals for team review. The [decision register](AIS-Requirements-v0.2.md#3-decisions-required-before-sign-off) governs disputed items.

## Release scope and stakeholders

This checklist is for scope review by the student team, mentor, and supervisor. It connects student outcomes to observable acceptance evidence. The working release covers one local practice session, from language and job selection through a score report. A feature marked TBD can be prototyped but cannot be counted as accepted until the team records a decision.

| Stakeholder | Need | Review responsibility proposed for this edition |
|---|---|---|
| Students preparing for company interviews | Independent practice, relevant questions, understandable feedback | Try representative sessions and identify the next answer to improve. |
| Project manager and business analyst | A feasible release within four weeks | Resolve scope, rank work, and reconcile the BRD with release criteria. |
| Developers and QA | Unambiguous behavior and observable outcomes | Implement approved paths and collect reproducible evidence. |
| FPT mentor and supervisor | Demonstrable progress and a realistic final presentation | Review trade-offs, technology constraints, and acceptance evidence. Formal sign-off authority is TBD. |

### Assumptions and constraints

- The five-person team plans to demonstrate the product on 2027-01-22. The working budget provides no dedicated server. External service permissions are TBD.
- The student can supply a readable cover letter. A working microphone and audio output are assumed for spoken practice. An approved text path would remove the microphone dependency for that path.
- Existing models and voices must fit the selected laptop. Suitability across languages is TBD until measured. Installation requires access to approved packages and model files.
- **TBD (D-08)** — webcam capture, expression analysis, a changing interviewer face, registration, persistent history, and hiring predictions are proposed exclusions.
- **N/A for this release** — employer hiring decisions, production recruiting integrations, and training a new foundation model. The service provides practice with existing models.

### How decisions affect acceptance

For each decision, record the selected option, decision maker, date, affected IDs, and evidence. Until recorded, the owner and due date are TBD. Recheck dependent rows in the matrix after a change. Proposed build orders remain TBD. For RQ-12 through RQ-15 a separate feature build order is N/A because these conditions apply across features.

## 1. Release objective

A university student preparing for a company job interview can practice alone without an account. The student supplies a cover letter, chooses a job and language, answers questions aloud, and reviews feedback and scores. The report should help the student choose an answer to improve and understand how to revise it.

This document defines release outcomes and acceptance criteria. The [SRS](AIS-SRS-v0.2.md) specifies what the student sees and what the software does. The [SRD](AIS-SRD-v0.2.md) assigns responsibilities to components and defines technical checks. The three documents describe planned behavior. No test results or team approval are implied.

**Business links** use the project's BRD identifiers. BR-1 covers personalization, BR-2 spoken practice and fallback, BR-3 follow-ups, BR-4 feedback and reporting, and BR-5 language support.

## 2. Release checklist

The Markdown draft includes RQ-1 through RQ-11 in the first release. The decision register below flags conflicts with the PDF. A numbered decision qualifies only the disputed part of a row. Priorities describe build order, with 1 first. “Proposed” marks an order the team has yet to approve.

| ID | Acceptance criterion | Order | Business link | SRS coverage |
|---|---|---|---|---|
| RQ-1 | Select Korean, English, or Vietnamese. Questions and speech recognition use the selected language. Verify feedback under the chosen language policy (D-01, D-02). | 1 proposed | BR-5 | FR-2, FR-8, FR-14, FR-17 |
| RQ-2 | Switch the display language at any stage without losing entered text, the current question, or progress. | 3 proposed | BR-5 | FR-1 |
| RQ-3 | Choose IT development, marketing, or sales and customer service. Add a fourth job through a data file without editing code. | 1 proposed | BR-1 | FR-3 |
| RQ-4 | Paste a cover letter. Block an empty submission with an explanation. If uploads are approved, allow review and editing of extracted text (D-04). | 1 proposed | BR-1 | FR-4 to FR-6 |
| RQ-5 | Verify that personalized questions reflect the job and can be traced to the letter. Reject invented experiences (D-05). | 1 | BR-1 | FR-8, FR-9 |
| RQ-6 | Read each question on screen, hear it aloud, and replay it. | 2 proposed | BR-2 | FR-10 |
| RQ-7 | Check the microphone, record an answer, review the transcript, and replace an attempt before continuing. | 1 | BR-2 | FR-7, FR-13 to FR-15 |
| RQ-8 | With the microphone blocked, complete the interview and obtain a report using typed answers if approved (D-03). | 1 proposed | BR-2 | FR-16 |
| RQ-9 | Receive a clearly labeled follow-up tied to the preceding answer when more detail is needed (D-05). | 2 | BR-3 | FR-11, FR-12 |
| RQ-10 | Review a strength and an improvement for each evaluated answer. Check supporting evidence against the confirmed text. | 1 | BR-4 | FR-17 |
| RQ-11 | Review scores and an overall comment. Early completion uses only confirmed answers. With none, return to setup. | 3 | BR-4 | FR-18 to FR-20 |

### Quality and operating conditions

| ID | Acceptance criterion | SRS coverage |
|---|---|---|
| RQ-12 | Keep the letter, voice, and answers away from external AI services. Demonstrate the proposed offline configuration in each supported language. | NFR-1 |
| RQ-13 | Under the draft retention policy, starting a new interview or closing the page leaves no previous session content in the application (D-07). | FR-21, NFR-2 |
| RQ-14 | Show the current operation during processing. Measure latency on the presentation computer before setting targets. | NFR-3 |
| RQ-15 | Under the proposed compatibility target, complete the flow in current Chrome and Edge, at 375 px width, and by keyboard alone. | NFR-4, NFR-5 |

The team selected local generative AI, speech-to-text (STT), and text-to-speech (TTS). Running all three offline on one computer is the proposed deployment. The team will use existing models and prepare evaluation material without training a model.

## 3. Decisions required before sign-off

| ID | Working assumption | Decision and source difference |
|---|---|---|
| D-01 | **TBD** — Test Korean, English, and Vietnamese for both language controls. | F-01 requires Vietnamese and F-71 lists it as an idea. Confirm release coverage after checking text, voice availability, and recognition quality. |
| D-02 | **TBD** — Keep the interview language fixed and the display language switchable. | The Markdown drafts assign feedback to the interview language. Prototype F-63 and proposed S-17 use the display language. Test cross-language quality and decide whether feedback changes on the report. |
| D-03 | **TBD** — Include typed fallback in planning. | RQ-8 requires it and F-70 treats it as optional. Decide on typed fallback and transcript editing separately. |
| D-04 | **TBD** — Support paste. Evaluate editable imports of TXT, PDF, and DOCX up to 5 MB each. | The PDF leaves uploads open. Confirm formats, size, text length, HWP, and scanned PDF handling. |
| D-05 | **TBD** — Plan five main questions and at most one follow-up per main question. | Confirm counts, triggers, and whether the introduction and common questions require cover-letter evidence. Decide whether answers have a time limit or suggested duration. |
| D-06 | **TBD** — Trial four dimensions scored 1–5. | Approve rubric anchors, feedback examples, scoring of follow-ups separately or with main answers, aggregation, and selection of the first answer to revise. |
| D-07 | **TBD** — Avoid persistent interview history. | Decide whether transient files are permitted, when cleanup runs, and how to handle unexpected page closure. |
| D-08 | **TBD** — Defer webcam use, expression analysis, animated interviewer expressions, accounts, saved history, and hiring predictions. | Confirm exclusions. Define the purpose of any camera feature before adding it. F-72 and F-73 remain ideas. |
| D-09 | **TBD** — Use the proposed build order and trial environment. | Approve proposed priorities, presentation computer, local tools, timing limits, and quality thresholds. See the SRD for technical choices. |

## 4. Evidence for release review

1. **Prepare content.** Move job topics and evaluation guidance from the team table into job files. Curate common questions from the prototype, including self-introduction, workplace disagreement, and motivation for applying. Write rubric levels and sample answers.
2. **Run the checklist.** Before the presentation, run [SRS tests T-1 through T-15](AIS-SRS-v0.2.md#6-acceptance-tests) and the applicable SRD checks. Record the build, environment, decisions used, expected and actual behavior, and unresolved defects. Mark undecided variants as pending.
3. **Evaluate quality.** Compare human and AI scores by dimension. Measure recognition errors separately by language, review question grounding, and record response times using the [SRD measurement plan](AIS-SRD-v0.2.md#6-measurement-plan).
4. **Check student outcomes.** Ask university students whether they could practice independently, handle unexpected follow-ups, and identify one answer to revise. Record their proposed change and whether the feedback helped.

## 5. Source conventions

This set consolidates requirements(1).md, srs(1).md, REQUIREMENTS(2).pdf, and SRD(1).pdf. The PDFs are dated 2026-12-29. RQ identifiers retain the Markdown release checklist. FR, NFR, and T identify software behavior, quality requirements, and tests. F and N retain the product PDF numbering. S identifies the system PDF requirements. D identifiers organize open decisions across this edition.

## 6. Dependencies and release control

A decision is ready to close when the team records the selected behavior and the checks that will demonstrate it. The matrix below lists prerequisites. These are implementation and validation dependencies, not a mandatory sequence of screens.

| Dependency | Affected release criteria | Evidence needed before acceptance |
|---|---|---|
| Language assets and voice coverage | RQ-1, RQ-2, RQ-6, RQ-7, RQ-10 | Per-language checks and D-01, D-02 decisions |
| Job content and readable application text | RQ-3 to RQ-5 | Fourth-job test, input validation, evidence checks, D-04 and D-05 |
| Microphone and text recovery policy | RQ-7, RQ-8 | Permission and failure tests for D-03 |
| Confirmed answers and evaluation policy | RQ-9 to RQ-11 | Approved follow-up rules and rubric under D-05 and D-06 |
| Local runtime, resource limits, and cleanup | RQ-12 to RQ-15 | D-07 and D-09 decisions, clean installation and measured offline runs |

**Review gate.** Record each in-scope result as pass, fail, or TBD with a reason. Use N/A only for a documented exclusion. Review unresolved defects, approve or defer conditional features, and record sign-off before promoting the draft. Release approval and test outcomes are TBD.

## Cross-document traceability matrix

Each row links a release outcome to its business driver, software and system requirements, and verification. BR identifiers refer to the BRD. FR and NFR identifiers here always refer to the SRS, even where the BRD has similarly numbered entries. “Shared” indicates a cross-cutting constraint.

| Release | BRD | Software | System | Tests | Decision |
|---|---|---|---|---|---|
| RQ-1 | BR-5 | FR-2, FR-8, FR-14, FR-17 | S-17, S-20, S-22 | T-1, T-2 | D-01, D-02 |
| RQ-2 | BR-5 | FR-1 | S-33 | T-2, T-19 | D-02 |
| RQ-3 | BR-1 | FR-3 | S-32 | T-3 | D-09 |
| RQ-4 | BR-1 | FR-4, FR-5, FR-6 | S-40 | T-5, T-6, T-16 | D-04 |
| RQ-5 | BR-1 | FR-8, FR-9, NFR-12 | S-10, S-11, S-12 | T-3, T-4 | D-05 |
| RQ-6 | BR-2 | FR-10 | S-22 | T-1, T-14 | D-01 |
| RQ-7 | BR-2 | FR-7, FR-13, FR-14, FR-15 | S-20, S-21, S-23 | T-1, T-7, T-9 | D-03 |
| RQ-8 | BR-2 | FR-16 | S-23 | T-7 | D-03 |
| RQ-9 | BR-3 | FR-11, FR-12, NFR-12 | S-10, S-11, S-13 | T-8 | D-05 |
| RQ-10 | BR-4 | FR-17, NFR-12 | S-14, S-15, S-17 | T-9, T-10, T-20 | D-02, D-06 |
| RQ-11 | BR-4 | FR-18, FR-19, FR-20, NFR-12 | S-14, S-16, S-41 | T-10, T-11, T-17 | D-06 |
| RQ-12 | Shared | NFR-1, NFR-6, NFR-8 | S-01, S-03, S-04, S-40, S-42 | T-13, T-16, T-18 | D-09 |
| RQ-13 | Shared | FR-21, NFR-2, NFR-7 | S-02, S-03, S-41, S-46 | T-12, T-17, T-18 | D-07, D-08 |
| RQ-14 | Shared | NFR-3, NFR-9 | S-30, S-31, S-43, S-44 | T-14, T-20 | D-09 |
| RQ-15 | Shared | NFR-4, NFR-5, NFR-10, NFR-11 | S-32, S-33, S-42, S-45 | T-3, T-15, T-18, T-19 | D-09 |

## Glossary and references

| Term | Meaning |
|---|---|
| AI / LLM | Artificial intelligence / large language model |
| STT / TTS | Speech-to-text / text-to-speech |
| UI / QA | User interface / quality assurance |
| OS / CPU / GPU / RAM | Operating system / central processing unit / graphics processing unit / random access memory |
| API / JSON | Application programming interface / JavaScript Object Notation |
| SLA | Service-level agreement |
| BRD / SRS / SRD | Business Requirements Document / Software Requirements Specification / System Requirements Document |
| RQ / FR / NFR / S / T / D | Release requirement / functional requirement / non-functional requirement / system requirement / acceptance test / open decision |
| Interview language | The language of questions, playback, and transcription. Feedback language is TBD (D-02). |
| Display language | The language of controls and guidance. |
| Confirmed answer | Text accepted by the student before continuing. |

**Companion set** — [Release checklist](AIS-Requirements-v0.2.md) · [Software specification](AIS-SRS-v0.2.md) · [System specification](AIS-SRD-v0.2.md). Keep all three files in the same directory.

**Project sources** — AI-Interview-Simulator-BRD.md (business objectives and constraints), requirements(1).md and srs(1).md (original Markdown drafts), REQUIREMENTS(2).pdf and SRD(1).pdf (2026-12-29 drafts). Prototype observations describe the source documents. They do not establish implementation status.
