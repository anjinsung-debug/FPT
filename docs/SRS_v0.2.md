# AI Interview Simulator — Software Requirements Specification

**First release · Review draft · 2026-12-30**  
[Release requirements and decision register](AIS-Requirements-v0.2.md) · [System requirements](AIS-SRD-v0.2.md)


## Document control

| Field | Value |
|---|---|
| Project | AI Interview Simulator |
| Document ID | AIS-SRS-001 |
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

## Purpose, users, and operating assumptions

This specification gives developers, designers, and QA a common basis for implementing and verifying the first release. The product is a browser interface to a local interview service. The service coordinates models and reusable content as described in the SRD. Only the student interacts with the running application.

| User or context | Characteristics | Implication |
|---|---|---|
| Student | May practice in a language different from the interface language | Keep both choices explicit and preserve the interview language. |
| Student using a keyboard or narrow screen | May navigate without a mouse or at 375 px | Keep controls reachable, labeled, and visible throughout the flow. |
| Student without a working microphone | May deny permission or lose the device | Explain the failure. Typed recovery is TBD under D-03. |
| Administrator or recruiter | N/A in the single-user release | No administrative or hiring workflow is specified. |

The proposed environment is a recent Chrome or Edge browser, a locally installed controller, downloaded language and speech assets, and accessible audio devices. OS versions, hardware limits, and tested browser builds are TBD under D-09. The microphone permission decision belongs to the user. Translation resources, job definitions, and an approved scoring rubric are dependencies. No external AI transfer is permitted. The candidate framework and model must remain replaceable until evaluation is complete.

## External interfaces

| Interface | Input and output | Failure or boundary condition | Verification |
|---|---|---|---|
| User interface | Setup, preparation, question, answer, review, scoring, and report screens expose the actions in Section 2. | Keep entered content on recoverable errors and identify the affected step. | T-1, T-2, T-14, T-15 |
| Audio hardware | Capture a microphone stream only during recording. Play the selected question through available audio output. | Denied input invokes FR-16. Unavailable output leaves readable text. Supported codecs and rates are TBD. | T-7, T-14 |
| Local file system | If approved, receive a chosen file and return editable Unicode text. | No silent replacement on failure. Parser choice and limits are TBD under D-04. | T-5 |
| Software services | Pass the explicit language and relevant content to local generation, transcription, and synthesis tools. Validate the returned data before display. | Apply Section 5 on invalid, empty, or missing responses. | T-4, T-7, T-9, T-14 |
| Browser communication | The browser exchanges session commands, text, audio, and results with the local controller. | Proposed loopback-only transport. Protocol, endpoints, message limits, and timeouts are TBD. Remote identity provider integration is N/A. | T-13, T-16 |

## Data requirements and business rules

| Data | Required content and validation | Lifetime |
|---|---|---|
| Job and language settings | Supported job identifier, interview language, display language | Session selection. Reusable job definitions persist separately. |
| Cover letter | Reviewed, nonempty text. Preserve exact sentences used as evidence. | Active session under D-07. Upload staging policy TBD. |
| Questions | Text, sequence, type, and parent for follow-ups. For personalized prompts retain the supporting sentence. | Active session |
| Audio | Separate microphone attempts from replayable question audio. | Release recorded speech after transcription under the draft policy. Reuse question audio for replay only within the session. |
| Answers | Associate the final confirmed text with its question. Distinguish it from earlier attempts. | Exclude replaced attempts from evaluation. Cleanup under D-07. |
| Scores and feedback | Per-dimension values, evidence, strengths, suggestions, and overall comment. Validate ranges and exact quotations. | Current report only. History is outside the working scope. |
| Diagnostic data | Operation name, elapsed time, and error category without personal content | Retention period and approved location TBD. |

**Business rules.** A display-language switch preserves the interview. Confirmation determines which answer is evaluated. A follow-up belongs to its main question and cannot start an unlimited chain. Only confirmed answers count toward early completion. Missing evaluations must be identifiable to the student. Their treatment in averages is TBD under D-06. Practice scores cannot determine hiring outcomes.

## 1. Scope and interpretation

The application serves one type of user, a university student preparing for a company interview. The student can complete one practice session without logging in. The proposed exclusions are listed under D-08. The source prototype illustrates screens and transitions. The source SRS reports that real AI, recording, and playback were still unimplemented.

A **main question** belongs to the initial set. A **follow-up** depends on the immediately preceding answer. A **confirmed answer** is the text the student accepts before continuing. A recording or unconfirmed transcript is an attempt. Only confirmed text enters the evaluation.

In the tables, PDF references retain the original source classification. **Required** means listed as required by the team, **draft** means a tentative team choice, **UI** means demonstrated in the prototype, **idea** means optional, and **proposal** means awaiting agreement. These labels apply to the cited PDF items. Additional Markdown rules appear in the behavior column. D identifiers refer to the shared [decision register](AIS-Requirements-v0.2.md#3-decisions-required-before-sign-off).

## 2. Session flow

| Screen or state | Student action | Result |
|---|---|---|
| Setup | Choose languages and job, enter a cover letter, optionally check the microphone, then start. | Invalid input stays on setup. Valid input opens preparation. |
| Preparing questions | Wait while the application reads the letter and prepares the set. | The first main question appears. |
| Question | Read, listen, replay, or begin an answer. | Recording or approved typed entry opens. |
| Answer | Speak and select Finish answer, or submit text. | The application transcribes voice input and displays the answer for review. |
| Review | Retry, edit if enabled, or confirm. | Retry returns to the same question. Confirmation leads to an eligible follow-up, the next main question, or scoring. |
| Scoring | Wait while the application evaluates confirmed answers. | The report opens when ready. |
| Report | Inspect scores and individual answers or start again. | A new interview opens an empty setup screen. |

## 3. Functional requirements

### 3.1 Setup and language

| ID | Observable behavior | PDF source |
|---|---|---|
| FR-1 | Switch the display language among Korean, English, and Vietnamese at any time. Update controls and guidance while preserving input, question number, current question, and answers. Feedback follows D-02. | F-63 UI |
| FR-2 | Choose one interview language from the same list before starting. Lock it for the session. Use it for questions, spoken playback, and transcription. Vietnamese scope remains open under D-01. | F-01 required, F-71 idea |
| FR-3 | Offer three roles — IT development, marketing, and sales and customer service. A new job data file adds a selectable role without code changes. | F-02, F-03 required |
| FR-4 | Accept pasted text. Under D-04, also accept TXT, PDF, and DOCX files no larger than 5 MB. | F-04 UI, upload draft |
| FR-5 | For an accepted upload, show extracted text in the editable input field. Use the reviewed text for generation. | Markdown import flow |
| FR-6 | When the cover letter is empty, prevent the interview from starting and explain what is missing. | F-04 UI |
| FR-7 | Provide a microphone check before the interview and display its result, including failure. | F-05 UI |

**Language case for D-02.** With an English interview and Korean display, the question and spoken prompt stay in English. Under the Markdown rule, feedback stays in English. Under the prototype rule, feedback appears in Korean and follows later display changes. In both cases preserve the original answer and its quoted evidence.

### 3.2 Questions

| ID | Observable behavior | PDF source |
|---|---|---|
| FR-8 | Generate main questions in the interview language using the job and letter. The draft count is five. The prototype uses one self-introduction, two personalized job questions, and two common questions. | F-10 required, F-11 draft, F-12 UI |
| FR-9 | Never attribute an experience to the student unless the letter supports it. Associate each personalized question with an exact source sentence. Confirm whether generic prompts also need evidence under D-05. | F-13 proposal |
| FR-10 | Show question text and read it aloud in the interview language. Listen again replays the same question. | F-20 required, F-21 UI |
| FR-11 | Base a follow-up on the last confirmed answer. The proposed trigger checks for missing situation, personal action, or result. Ask for one missing detail without judgment or hints. Skip a complete answer. The draft cap is one follow-up per main question. | F-30 required, F-31 draft, F-32 and F-33 proposal |
| FR-12 | Show the current question number and clearly identify follow-ups. | F-34, F-60 UI |

### 3.3 Answers

| ID | Observable behavior | PDF source |
|---|---|---|
| FR-13 | Let the student start and stop recording. While active, show a recording indicator and elapsed time. No time limit has been agreed. | F-23 UI |
| FR-14 | Convert recorded speech into text in the interview language and show it before advancing. | F-22 required, F-24 UI |
| FR-15 | Let the student answer the same question again before confirmation. Discard the superseded attempt from scoring. If editing is approved, use the corrected text for follow-ups and feedback. | F-24 UI, editing draft |
| FR-16 | Explain microphone failure. With D-03 enabled, accept typed answers and continue through the same review and reporting steps. | F-70 idea, RQ-8 included in Markdown |

### 3.4 Feedback, results, and exit

| ID | Observable behavior | PDF source |
|---|---|---|
| FR-17 | Show a strength and an improvement for each evaluated answer. Include a concrete suggestion. Proposed additions are an improved example and a highlighted, verified quote supporting the comment. Suppress unsupported feedback. | F-40 required, F-41 and F-42 proposal, F-43 UI |
| FR-18 | Show scores by dimension, an overall comment, and individual feedback that can be reopened. The proposed review priority is the lowest-scoring answer. See Section 4. | F-50 required, F-51 draft, F-52 and F-53 UI, F-54 and F-55 proposal |
| FR-19 | Explain that the AI scores are for practice and do not predict a hiring decision. | N-08 proposal |
| FR-20 | Ask for confirmation before ending early. On confirmation, report only completed answers. With none, return to setup. Canceling leaves the interview in progress. | F-61 UI, confirmation from Markdown |
| FR-21 | Start a new interview from the report. Clear the previous letter, answers, and report and show empty inputs. | F-62 UI |

## 4. Scoring and evidence

The draft rubric uses a 1–5 scale per dimension. The team must define levels 1, 3, and 5 with examples for each dimension. The specificity anchors below illustrate the intended level of detail.

| Dimension | Evaluation question |
|---|---|
| Relevance | Does the answer address the question asked? |
| Specificity | Can the reviewer identify the situation, the student's action, and the result? |
| Logic | Do the ideas follow naturally and have supporting reasons? |
| Job fit | Does the answer demonstrate something the chosen role requires? |

**Specificity examples** — 1 gives neither action nor outcome. At 3 the action is clear but the result is vague, such as “It went well.” At 5 the student gives a concrete action and a result supported by numbers or verifiable facts.

Proposed scoring rules under D-06:

- Keep each score with its supporting answer excerpt during the session. Distinguish a suggested answer from words the student actually used.
- Exclude pronunciation, intonation, and speed from scoring because transcription errors can obscure what the student said. Any delivery indicators are informational.
- Compare three evaluations of the same interview. The proposed maximum range for each dimension is one point (F-55).
- The prototype scores follow-ups separately. Decide whether to combine them with main answers, how to rank answers, and how to resolve ties or missing scores.

## 5. Quality and recovery

| ID | Requirement | PDF source |
|---|---|---|
| NFR-1 | Do not send application materials, recordings, or answers to external AI services. Run generative AI locally. Test local STT and TTS offline. | N-01 required, N-02 proposal |
| NFR-2 | Draft policy — hold session content in memory, release audio immediately after transcription, and clear session data when the page closes or a new session starts. See D-07 for temporary files. | N-03 draft |
| NFR-3 | Identify the current operation during question generation, speech processing, and scoring. Set targets after measuring delays on the presentation computer. | N-04 proposal |
| NFR-4 | Support current Chrome and Edge, desktop layouts, and 375 px width without horizontal overflow. | N-07 UI, dimensions draft |
| NFR-5 | Allow keyboard-only completion from setup through report. | Markdown draft |

### Proposed recovery behavior

| Condition | Expected response |
|---|---|
| Unsupported, oversized, or textless upload | Explain the rejection and retain the existing cover letter. |
| Microphone denied or disconnected | Explain the problem and offer typed entry if approved. |
| Silence, empty answer, unusably short transcript, or transcription failure | Prevent scoring. Offer retry or approved text entry. The short-text cutoff is open. Measure recognition errors by language (N-05 proposal). |
| Speech synthesis fails during a session | Keep the question visible and allow the student to continue. |
| Malformed model response (N-06 proposal) | Retry once. On repeated failure, use a prepared common question, skip the follow-up, or show that feedback is unavailable for the affected answer. |
| Question set or report still unavailable | Preserve entered content and offer a manual retry. |

## 6. Acceptance tests

Run each test against the decisions recorded for the build. Results for unapproved variants remain provisional.

| Test | Procedure and expected result | Coverage |
|---|---|---|
| T-1 | Complete a spoken interview in each target language. Check the main count and mix, question audio, replay, timer, transcript, feedback language, and completed report. | FR-2, FR-8, FR-10, FR-13, FR-14, FR-18 |
| T-2 | Switch display language in setup, mid-interview, and on the report. Verify preserved input, question, answers, progress, and D-02 behavior. | FR-1, FR-2 |
| T-3 | Hold the letter constant and change roles. Check topic changes. Add a fourth job file and complete an interview for it without a code change. | FR-3, FR-8 |
| T-4 | Use at least three fictional letters. Match each applicable question to its source and count unsupported experiences. Expect zero. | FR-8, FR-9 |
| T-5 | Import and edit each allowed format. Test the size boundary, oversized input, unsupported format, and textless file. Rejections preserve previous text. | FR-4, FR-5 |
| T-6 | Start with an empty letter. Expect an explanation and no transition. | FR-6 |
| T-7 | Test a working and blocked microphone. Verify status and complete a typed session if enabled. Test silence and transcription failure. | FR-7, FR-14, FR-16 |
| T-8 | Omit situation, action, and result in turn, then give a complete answer. Check context, label, cap, and skip rule. Inspect 20 follow-ups for judgments or hints. | FR-11, FR-12 |
| T-9 | Replace an answer and, if enabled, edit another. Check that only confirmed text affects feedback. Inject an invented quote and verify suppression. | FR-15, FR-17 |
| T-10 | Open each answer in the report. Check strengths, improvements, suggestions, dimensions, summary, practice notice, and proposed ranking. Repeat scoring under Section 4. | FR-17 to FR-19 |
| T-11 | Cancel early exit, then confirm it in separate runs with zero and two confirmed answers. Expect setup and a two-answer report respectively. | FR-20 |
| T-12 | Restart and close the page in separate runs. Inspect the UI, server state, files, and logs for residual session data. | FR-21, NFR-2 |
| T-13 | Disconnect the internet after installation and complete the spoken flow. Check local processing and absence of external transfers. | NFR-1 |
| T-14 | Observe progress and collect stage timings. Simulate invalid model output, failed playback, and report failure. Check recovery without losing confirmed answers. | NFR-3, N-06 |
| T-15 | Complete the flow in Chrome and Edge, at 375 px and desktop width, and using the keyboard alone. Check for clipping and inaccessible controls. | NFR-4, NFR-5 |

## 7. Additional quality requirements

These proposed requirements extend NFR-1 through NFR-5. Approval is TBD. No numerical threshold is assumed from the preliminary laptop trial.

| ID | Quality attribute and proposed behavior | Evidence |
|---|---|---|
| NFR-6 | Security. Accept session operations only from the intended local client. Reject malformed input and render submitted text as text. | T-16 |
| NFR-7 | Reliability. Ignore duplicate submissions and stale results. A failed retry must not create an extra confirmed answer. | T-17 |
| NFR-8 | Availability. Once installed, the service can complete a local session offline when dependencies are healthy. Identify unavailable dependencies at startup. A continuous hosted uptime SLA is N/A. Startup and recovery limits TBD. | T-13, T-18 |
| NFR-9 | Usability. Show a visible next action or recovery instruction at each waiting or failure state. Student completion target TBD. | T-7, T-14, T-15 |
| NFR-10 | Maintainability. Permit changes to job definitions and translation content without editing controller logic. Document model configuration. | T-3, T-19 |
| NFR-11 | Portability. Repeat installation and the core spoken flow on each approved OS and browser combination. OS matrix TBD. | T-15, T-18 |
| NFR-12 | AI output quality. Reject unsupported experiences and fabricated quotes. Check language choice, follow-up relevance, rating stability, and agreement with human scores. Agreement and transcription limits TBD. | T-4, T-8, T-9, T-10, T-20 |

### Additional acceptance tests

| ID | Procedure | Pass condition |
|---|---|---|
| T-16 | Inspect local bindings, submit an invalid request and a text-only markup sample, then inspect logs. | Reject unauthorized or invalid operations, render the sample literally, and keep personal content out of logs. |
| T-17 | Submit an answer twice, delay a response past reset, and interrupt a model operation. | Only one answer is confirmed. No prior result appears after reset. Recoverable failures offer a safe next action. |
| T-18 | Install on a clean target, stop a required component, then restore it and restart offline. | Identify the missing component, block unsafe startup, and complete a fresh offline session after restoration. |
| T-19 | Change a translation and a model setting, then restore the previous configuration. | Changes take effect without source edits. Reverting restores the original behavior. |
| T-20 | Run the SRD evaluation set and capture versions, language, errors, agreement, timings, and peak resource use. | Compare results with approved limits. Until limits exist, report measurements and mark the acceptance result TBD. |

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
