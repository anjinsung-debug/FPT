# AI Interview Simulator — System Requirements Document

**First release · Review draft · 2026-12-30**  
[Release scope and decisions](AIS-Requirements-v0.2.md) · [Software behavior and acceptance tests](AIS-SRS-v0.2.md)


## Document control

| Field | Value |
|---|---|
| Project | AI Interview Simulator |
| Document ID | AIS-SRD-001 |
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

## Purpose and context

This document allocates release requirements to the local system for developers, technical reviewers, and QA. It covers installation, runtime interfaces, recovery, resource needs, and verification. The context diagram shows the proposed system boundary. The project team installs the tools. A student operates one session on the installed computer.

```mermaid
flowchart TD
    Student["Student"] -->|Selections and text| UI
    UI -->|Questions and report| Student
    Devices["Microphone and speakers"] <-->|Audio| UI
    subgraph Local["Local interview system"]
        UI["Browser interface"] <-->|Session actions and results| Controller["Interview controller"]
        Controller <-->|Text and evidence| Model["Local language model"]
        Controller <-->|Speech and text| Speech["STT and TTS"]
        Files["Jobs, questions and rubric"] --> Controller
    end
    Installer["Installation packages"] -->|Setup only| Local
```

### Interface and failure boundaries

| Boundary | Exchange | Validation and recovery |
|---|---|---|
| Browser to local service | Setup choices, letter, session actions, audio, and report data | Validate inputs on the service. Reject stale results after reset. Transport and timeout values TBD. |
| Controller to input processor | Selected file and extracted text | Reject unsupported or empty content before changing session state. Approved parsers TBD. |
| Controller to language model | Tasks, language, approved context, and structured results | Check schema, ranges, and evidence under S-10 to S-17. |
| Controller to speech tools | Audio with language or question text with language | Check output availability and apply S-20 to S-23. Audio encoding TBD. |
| Controller to local content | Job definitions, translations, common prompts, and scoring criteria | Validate required entries before use. Show a missing-content diagnostic without private text. |
| External services | Installation downloads only in the proposed offline deployment | Runtime third-party AI endpoints and public API credentials are N/A. |

## 1. System boundary

The team selected generative AI running on the user's computer, speech recognition (STT), and speech synthesis (TTS). The following single-computer architecture, technical requirements, tools, formats, and numeric limits are proposals for review. The intended deployment needs internet access for installation and model downloads only.

The browser communicates with a local application server. The server extracts uploaded text, manages the interview, and invokes local model and speech components. A proposed Python implementation uses FastAPI and no database. Model names are configurable. Job definitions, common questions, and the rubric are reusable content. They are separate from the student's temporary session data.

### Component responsibilities

| Component | Input and responsibility | Output | Release coverage |
|---|---|---|---|
| Browser interface | Collect languages, job, cover letter, and voice or typed input. Handle playback, recording indicators, review, and navigation. | Requests to the controller and visible session state | RQ-1 to RQ-4, RQ-6 to RQ-8, RQ-11, RQ-14, RQ-15 |
| Input processor | Validate a proposed upload before replacing the current text. Extract readable content locally. | Editable text or a reason for rejection | RQ-4 |
| Interview controller | Track the active question, confirmed answers, follow-up eligibility, and session lifecycle. | Next state, scoring request, or reset | RQ-1, RQ-2, RQ-7 to RQ-9, RQ-11, RQ-13 |
| Question generator | Read interview language, job data, and reviewed letter. | Main questions and source sentences | RQ-3, RQ-5 |
| Follow-up generator | Examine interview language, job, preceding question, and confirmed answer. | Situation, action, and result flags plus an optional question | RQ-9 |
| Scorer | Apply the rubric to confirmed question–answer pairs using the target job and chosen feedback language. | Evidence, scores, strengths, improvements, and suggestions | RQ-10, RQ-11 |
| Report builder | Combine validated results across the interview. Compute averages and select an answer for revision under D-06. | Report with overall comment and answer details. Aggregation requires no additional model call. | RQ-10, RQ-11 |
| Local model runner | Execute generation and evaluation requests using configured settings. | Structured candidate responses | RQ-5, RQ-9, RQ-10, RQ-12 |
| STT / TTS | Convert recorded audio to text or question text to audio using the interview language. | Reviewable transcript or replayable question audio | RQ-6, RQ-7, RQ-12 |
| Content loader | Read job files, common questions, scoring rubric, and interface translations. | Localized content independent of code | RQ-1 to RQ-3, RQ-5, RQ-10 |

## 2. Session and data lifecycle

1. **Setup and preparation.** Validate local dependencies, check the microphone separately, and validate the reviewed letter. Lock the interview language at start. Generate and check the main question set.
2. **Question loop.** Display and play a question. Record, transcribe, and present the attempt for review. Typed input bypasses STT if enabled. Replace superseded attempts. Only confirmed answers may trigger follow-ups or scoring.
3. **Progression.** Track follow-ups against their parent question. After the permitted follow-up, advance to the next main question. Use the same completion path for normal and confirmed early exit. Return to setup if no answers were confirmed.
4. **Scoring and report.** Validate evidence before assembling the report. Keep the report available for the active page. Release data on reset or closure according to D-07.

**Retention conflict (D-07).** The Markdown SRS specifies server memory only and immediate disposal of transcribed audio. The PDF permits temporary files during an interview. Use memory as the working default. If approved tools require temporary files, define a cleanup mechanism for normal completion, restart, and unexpected termination. Remove temporary files at interview end and keep only the in-memory state needed to display the report. Exact cleanup behavior after an abrupt disconnect needs approval and testing.

## 3. Proposed system requirements and verification

S identifiers retain the system PDF numbering. FR, NFR, and T refer to the SRS. Each check describes expected evidence for review.

### 3.1 Local operation and privacy

| ID | System requirement | Verification | SRS link |
|---|---|---|---|
| S-01 | Run the language model, STT, and TTS on one computer after installation. | Disable internet access and finish one spoken interview in each language. | NFR-1, T-13 |
| S-02 | Restrict interview content to the active session under D-07. Release recorded audio after transcription and clear remaining state on reset or closure. | Inspect server state and application and temporary directories after each exit path. | FR-21, NFR-2, T-12 |
| S-03 | Exclude cover letters and answers from logs. | Use distinctive test phrases and search logs after success and failure. | NFR-2, T-12 |
| S-04 | Check required model and speech tools at startup. Identify a missing dependency and block interview start. A denied microphone permission is handled separately under S-23. | Stop the model runner or remove a required speech tool and verify the startup message. | FR-7, FR-16, T-7, T-13 |

### 3.2 Generation and scoring

| ID | System requirement | Verification | SRS link |
|---|---|---|---|
| S-10 | Request structured JSON and validate each response against its expected format before use. | Supply valid, malformed, and incomplete responses. Only valid structures reach downstream components. | T-14 |
| S-11 | Retry invalid output once. On a second failure, substitute a prepared common question, omit the follow-up, or flag feedback as unavailable for that answer. | Force two failures for each operation and confirm the session continues. Preserve inputs for manual retry if a whole report cannot be built. | FR-8, FR-11, FR-17, T-14 |
| S-12 | Verify each required source sentence against the reviewed letter. Replace unsupported questions. Under D-05, distinguish generic prompts from personal claims. | Run three letters, count replacements, and manually verify relevance as well as exact matches. | FR-9, T-4 |
| S-13 | Return presence flags for situation, action, and result. Ask for a missing detail without hints or judgment. Return no question when complete. Enforce the draft cap of one per main question in the controller. | Test each missing part and a complete answer. Attempt a second follow-up under the same parent. | FR-11, FR-12, T-8 |
| S-14 | Return a 1–5 score and evidence for each draft dimension, plus a strength, improvement, and suggestion. | Validate ranges and required fields on the evaluation set. | FR-17, FR-18, T-10 |
| S-15 | Check evidence and improvement quotes verbatim against the confirmed answer. Suppress feedback with fabricated quotations. | Insert an invented quote and verify that it never appears in the report. | FR-15, FR-17, T-9 |
| S-16 | Use fixed scoring settings for repeatable results. | Score the same record three times and compare each dimension with the proposed one-point range. | FR-18, T-10 |
| S-17 | Pass explicit output languages. Use interview language for questions and follow-ups. Trial display-language feedback against interview-language feedback under D-02. | Test mixed language pairs and change the display language on the report. Check original evidence remains intact. | FR-1, FR-2, FR-17, T-2 |

### 3.3 Voice

| ID | System requirement | Verification | SRS link |
|---|---|---|---|
| S-20 | Set the recognition language explicitly from the interview selection. | Compare known utterances and transcripts in all three languages. | FR-14, T-1 |
| S-21 | Block empty or unusably short transcripts from scoring and request another attempt. Decide the cutoff using representative answers. | Record silence and short valid answers to check false rejection. | FR-15, T-7 |
| S-22 | Synthesize in the interview language and reuse current question audio for replay. Keep text available on playback failure. | Verify a replay makes no additional synthesis request. Simulate playback failure. | FR-10, T-1, T-14 |
| S-23 | Report unavailable microphone access before interview start. Route approved typed input to review without recognition. | Deny permission, check the message, and exercise D-03. | FR-7, FR-16, T-7 |

### 3.4 Timing, content, and interface

| ID | System requirement | Verification | SRS link |
|---|---|---|---|
| S-30 | Measure Finish answer to next question. Record STT, model, and TTS durations separately. Distinguish student review time from processing time. | Inspect timing records from ten full interviews and compare the breakdown with elapsed time. | NFR-3, T-14 |
| S-31 | Show the current operation while the student waits, including preparation and scoring. | Observe status changes throughout a full session. | NFR-3, T-14 |
| S-32 | Store job data, common questions, and rubric outside source code. Support one file per job. | Add a fourth job file and exercise its topics and evaluation guidance. | FR-3, FR-8, T-3 |
| S-33 | Use one interface translation table per display language. Keep interview state separate from display text. | Switch languages on every screen. Check for stale labels, lost input, overflow, and keyboard access. | FR-1, NFR-4, NFR-5, T-2, T-15 |

## 4. Illustrative data contracts

Field names and values below are proposals. The examples use fictional material. Localized job labels demonstrate the supported scripts. The question example shows one entry from a larger set.

### Job definition

```json
{
  "id": "sales",
  "name": {
    "ko": "영업·고객 응대",
    "en": "Sales and customer service",
    "vi": "Bán hàng và chăm sóc khách hàng"
  },
  "topics": ["persuasion", "resolving a conflict", "reaching a goal"],
  "evaluation_view": "Did the applicant identify the other person's needs and act on them?"
}
```

### Main question

```json
{
  "questions": [
    {
      "text": "What was the hardest decision you made while leading the five-person team?",
      "based_on": "I led a five-person team project."
    }
  ]
}
```

### Follow-up decision

```json
{
  "has_situation": true,
  "has_action": false,
  "has_result": true,
  "follow_up": "What did you personally do at that point?"
}
```

When all three flags are true, return JSON null for the follow-up.

### Scored answer

Confirmed text for this independent example: “A customer reported a delivery delay. I called the warehouse and arranged a replacement. The customer received it the next day.”

```json
{
  "scores": {
    "relevance": {"score": 4, "evidence": "A customer reported a delivery delay."},
    "specificity": {"score": 4, "evidence": "The customer received it the next day."},
    "logic": {"score": 4, "evidence": "I called the warehouse and arranged a replacement."},
    "job_fit": {"score": 3, "evidence": "arranged a replacement"}
  },
  "went_well": "You described your own action and a concrete outcome.",
  "to_improve": {
    "comment": "Explain why a replacement suited the customer.",
    "quote": "I called the warehouse and arranged a replacement.",
    "suggestion": "Describe how you checked the customer's preferred resolution."
  }
}
```

## 5. Technology candidates and environment

| Area | Candidate or observation | Decision needed |
|---|---|---|
| Interface | Connect the existing multilingual HTML prototype to a local server, or rebuild the screens in Streamlit. | Compare reuse of the current layout and translations with the integration effort and cost of rebuilding. |
| Application | Python with FastAPI for the local server option. | Select the interface and integration approach together. |
| Generation | Ollama with a configurable model such as qwen2.5:7b and structured JSON output. | Measure Korean and Vietnamese quality, cross-language feedback, model size, and stable scoring settings. |
| Recognition | faster-whisper with a multilingual Whisper model. | Balance recognition errors against latency on the selected laptop. |
| Synthesis | Piper or installed operating-system voices. | Verify offline quality in each language. The source team had not confirmed a Korean Piper voice. |
| Hardware and browser | Presentation laptop undecided. Target current Chrome and Edge. | Select hardware and record versions before setting performance limits. |

**Preliminary observation.** The system draft reports six samples on an Apple M5 laptop with 24 GB of memory. With qwen2.5:7b, analyzing answers to one question took 5–12 seconds. This small trial measures one operation. Full interview latency and release thresholds remain open.

## 6. Measurement plan

| Area | Proposed sample | Measurement and evidence |
|---|---|---|
| Scoring | 20–30 human-rated answers, including strong, weak, and long but low-content examples | Compare AI and team ratings per dimension. Report the mean absolute difference as a proposed measure. Separately run the three-pass stability test. |
| Speech recognition | At least 10 team-recorded interview answers per language | Compare each transcript to a reference. Record character error rate and retry frequency per language. Agree on normalization before comparing languages. |
| Question grounding | At least three team-written fictional cover letters | Record supporting sentences, unsupported claims, replacements, and changes when the job changes. |
| Responsiveness | Ten full interviews on the selected presentation computer | Record stage durations, answer-to-next-question delay, and report time. Set targets from these observations and retest. |
| Offline operation | One complete spoken run per supported language | Record successful report completion, tool availability, and any external requests. |

**Optional supplementary data.** The team's 2026-12-29 notes list FLEURS for the three languages, Zeroth-Korean for Korean, and L2-ARCTIC for English spoken by Korean and Vietnamese speakers. These are read-speech candidates. Check licensing before use and keep results separate from interview speech. The team reported finding no public human-scored Korean or Vietnamese interview answers and planned its own scoring set. It excluded the AI Hub Korean interview dataset because its notes flagged applicant eligibility and overseas-use restrictions.

## 7. Technical decisions for review

Resolve the following alongside the [release decisions](AIS-Requirements-v0.2.md#3-decisions-required-before-sign-off).

- **D-01 and D-02** — Confirm local voices and multilingual recognition. Compare feedback quality across language pairs and decide whether to fall back to the interview language.
- **D-03 and D-04** — Confirm typed bypass, editing, upload parsers, scanned files, and handling of microphone or transcription failure.
- **D-05 and D-06** — Set generation count, generic-question evidence policy, short-answer threshold, scoring settings, and aggregation rules for follow-ups and missing feedback.
- **D-07** — Verify the chosen libraries can meet the agreed memory and cleanup policy, including interrupted sessions.
- **D-08** — If an interviewer face is approved, assess competition for local resources. The PDF suggests trialing a few still expressions before real-time animation.
- **D-09** — Choose the interface, computer, runner, model sizes, and acceptance thresholds. Record tested configurations with the results.

## 8. Deployment and capacity requirements

Minimum means the lowest verified configuration that completes the approved flows. Recommended means a tested configuration meeting the approved quality and latency targets. The first trial is evidence for planning only.

| Resource | Minimum | Recommended | How to determine it |
|---|---|---|---|
| CPU architecture and cores | TBD | TBD | Profile cold start, sustained generation, and speech processing. |
| GPU or accelerator and video memory | TBD | TBD | Compare CPU-only and accelerated runs. Dedicated video memory is N/A on unified-memory systems. |
| RAM or unified memory | TBD | TBD | Record peak use with all required models loaded and during transitions. |
| Disk capacity | TBD | TBD | Measure installed tools, models, voices, working space, and update overhead. |
| OS and runtime versions | TBD | TBD | Verify installation, audio permissions, local execution, and cleanup on each candidate. |
| Browser | Chrome or Edge, minimum build TBD | Current tested builds TBD | Complete SRS T-15 and record exact versions. |
| Audio | Accessible input and output for spoken practice | Device models TBD | Check capture, replay, denial, and disconnection. |
| Network | Installation access to obtain dependencies | Runtime internet bandwidth N/A for offline mode | Disable external connectivity and run T-13. |

### Additional proposed controls

Approval and exact implementation choices are TBD. These controls extend the original system requirements.

| ID | Requirement | Check |
|---|---|---|
| S-40 | Limit the service to the local machine, validate permitted client origins and payloads, and exclude personal content from diagnostics. | T-16, inspect service bindings and rejected requests. |
| S-41 | Associate requests with the active session and operation. Discard obsolete responses and prevent duplicate commits. | T-17, compare confirmed answer counts and report contents. |
| S-42 | Maintain a versioned installation manifest for the runtime, libraries, model runner, model files, language assets, and voices. Verify integrity and compatibility before use. | T-18, reproduce installation and simulate an unavailable asset. |
| S-43 | Check model availability at startup. Record cold-load times separately from inference. If loading fails, identify the component and offer recovery. Loading strategy and limits TBD. | T-18, T-20 |
| S-44 | Record peak processor, memory, accelerator, and storage use without session content. Set limits after capacity testing. | T-20, compare the selected configurations with the resource table. |
| S-45 | Keep model identifiers, approved settings, and content paths in replaceable configuration. Retain a known working configuration for rollback. | T-19, restore and repeat the offline smoke test. |
| S-46 | On unrecoverable process loss, clear abandoned transient data before a new session. Do not expose a previous report. Cleanup deadline and recovery time TBD. | T-12, T-18, terminate during transcription and inspect startup cleanup. |

### Installation, update, and recovery procedure

1. Select the OS and computer. Check free space, audio devices, and runtime compatibility. Record the configuration and its measured resource limits.
2. Obtain the approved packages, model weights, voices, and content. Verify versions, integrity, and license suitability. Exact package versions and distribution format are TBD.
3. Configure local paths, model identifiers, and the permitted local browser connection. Start the service and verify each language and dependency. Connection port and startup timeout are TBD.
4. Disconnect external networking. Run setup, capture, transcription, replay, scoring, report review, and cleanup. Record failures by component without retaining personal inputs.
5. Before updating, preserve the last working manifest and configuration. If checks fail, restore the prior versions and rerun the offline test. On removal, delete application-owned transient data. Shared model removal policy is TBD.

### Technical risks and contingencies

| Risk | Observable signal | Response and verification |
|---|---|---|
| Memory contention or slow inference | Load failure, resource pressure, or long waits | Compare smaller models and loading strategies. Recheck accuracy and timing with T-20. |
| Incomplete voice coverage or poor multilingual feedback | Missing voice, frequent retries, or incorrect language | Review each language with a proficient speaker and resolve D-01 and D-02 before release. |
| Unreliable model output | Invalid structures, invented evidence, or unstable scores | Apply S-10 to S-16 and evaluate with T-4, T-9, and T-10. |
| Device loss or service interruption | Silent recording, playback failure, or stalled operations | Apply SRS Section 5. If the process is lost, start clean under S-46. |
| Sensitive data left behind | Session text in files, logs, or a later report | Block acceptance until cleanup and isolation pass T-12 and T-16. |
| Package or model update changes behavior | Regression in any supported language | Restore the verified configuration and repeat T-18 to T-20. |

Hosted failover, multi-node deployment, and account database restoration are N/A for the proposed single-computer release. In-session retry assumes the controller is still running. Recovery of an interrupted interview from persistent history is outside the working scope under D-07 and D-08.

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
