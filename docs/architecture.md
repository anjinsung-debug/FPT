# System Architecture

This is a **proposal** for how to divide the first release into components and connect them. It is based on the v0.2 documents.

- [BRD](BRD_v0.2.md): why we are building this
- [Requirements](Requirements_v0.2.md): release criteria and open decisions (D-01 to D-09)
- [SRS](SRS_v0.2.md): screens and behavior (FR, NFR)
- [SRD](SRD-v0.2.md): system requirements (S)
- [Tech stack](tech-stack.md): tools and their status

A `D-` number marks something the team has not decided yet. Only the clickable prototype exists today. Nothing else in this document has been built.

## 1. Overview

Everything runs on **one computer**. The internet is needed only for installation. Cover letters, recordings, and answers are never sent to an external AI service (NFR-1).

```mermaid
flowchart TB
    student(["Student"])

    subgraph pc["One computer, works offline"]
        subgraph browser["Browser: Chrome or Edge"]
            ui["<b>Web UI</b><br/>setup, interview,<br/>and report"]
            audio["<b>Recording<br/>and playback</b>"]
        end

        subgraph server["Local server: Python, FastAPI (127.0.0.1)"]
            api["<b>API</b><br/>request checks"]
            controller["<b>Interview controller</b><br/>question order,<br/>confirmed answers,<br/>follow-up limit"]
            session[("<b>Session memory</b><br/>deleted after<br/>the interview")]
            input["<b>Input processor</b><br/>text from files<br/>(D-04)"]
            ai["<b>AI tasks</b><br/>questions,<br/>follow-ups, scoring,<br/>feedback"]
            check["<b>Result validator</b><br/>format, quotes,<br/>score range"]
            report["<b>Report builder</b><br/>averages, answer<br/>to revise first"]
            speech["<b>Speech service</b><br/>STT, TTS"]
            loader["<b>Content loader</b>"]
            health["<b>Health check<br/>and timing</b>"]
        end

        llm["<b>Language model</b><br/>candidate: Ollama"]
        voice["<b>Speech models</b><br/>candidates:<br/>faster-whisper,<br/>Piper"]
        files[/"<b>Content files</b><br/>jobs, questions,<br/>rubric, UI text,<br/>settings"/]
    end

    student <--> ui
    student <--> audio
    ui <-->|"text, progress"| api
    audio <-->|"audio"| api
    api --> controller
    api --> input
    api --> health
    controller <--> session
    controller --> ai
    controller --> speech
    controller --> report
    ai <--> llm
    ai --> check
    speech <--> voice
    loader --> files
    health -.->|"startup check"| llm
    health -.-> voice
    controller --> loader
```

Image version for slides: [system-architecture.png](diagrams/system-architecture.png)

## 2. Key decisions

| Decision | Reason | Related |
| --- | --- | --- |
| Use local AI models only, for now (**decided** 2026-12-30) | Cover letters and answers stay on the computer. The team has no server budget, and there is no fee per interview | NFR-1, S-01 |
| Build on the existing HTML prototype (**decided** 2026-12-29) | It already has three languages, a 375 px layout, and the screen flow | FR-1, NFR-4, NFR-5 |
| Run one server program, divided into modules | One user, one computer, and a four-week schedule give no reason to split it into several services | S-01 |
| Serve the web UI from the same server at `http://localhost` | Microphone permission and server access are unreliable when the file is opened directly. A single address also makes it easier to block requests from other sites | S-40 |
| Merge spoken and typed answers at the **confirmed text** | Follow-ups and scoring do not need to know how the answer was entered. The full flow can be finished before speech works | FR-14 to FR-16 |
| Let code control order and limits. The AI only writes text | A model could change the number of follow-ups or the next step from run to run | FR-11, S-13 |
| Show AI results only after validation | This blocks invented experiences and quotes | S-10 to S-15 |
| Keep one session in memory, with no database (D-07) | Saved history is out of scope, and one place to delete is easy to check. If another tab already has an interview, ask before replacing it | FR-21, S-02 |
| Put AI, STT, and TTS each behind one function, with model names in a settings file | The models are not chosen yet. Team members can work separately by returning fake results from these functions | S-45, D-09 |

## 3. Components

| Component | Responsibility | Does not do | Related |
| --- | --- | --- | --- |
| Web UI | Input, microphone check, recording, playback, answer review, display language, progress messages, practice-score notice | Calculate scores or choose the next question | FR-1, FR-2, FR-7, FR-10, FR-12, FR-13, FR-15, FR-19, FR-20, S-31, S-33 |
| API | Check request format and origin. Reject outdated requests | Apply interview rules | NFR-6, S-40, S-41 |
| Input processor | Check file type and size, extract text, check cover letter length (including pasted text) | Keep files | FR-4, FR-5 |
| Interview controller | Current question, confirmed answers, follow-up limit, ending, and deletion | Call models directly | FR-6, FR-11, FR-20, FR-21, NFR-7, S-46 |
| AI tasks | Write questions, find what an answer is missing, score answers | Release results without validation | FR-8, FR-9, FR-11, FR-17, S-16, S-17 |
| Result validator | Check JSON format, the 1–5 range, and that each quote is in the original text. Retry once on failure | Judge whether the content is good | NFR-12, S-10, S-11, S-12, S-14, S-15 |
| Report builder | Average each dimension, pick the answer to revise first, and write the overall comment (D-06) | Call a model again | FR-18 |
| Speech service | Transcribe in the interview language, reject very short results, reuse question audio | Keep recordings | FR-10, FR-14, FR-16, S-20, S-21, S-22, S-23 |
| Content loader | Read jobs, common questions, rubric, and UI text. Report missing entries | Handle student data | FR-3, NFR-10, S-32 |
| Health check and timing | Check models and speech tools at startup. Record time and resource use for each step | Record cover letters or answers | NFR-3, NFR-8, NFR-9, S-03, S-04, S-30, S-43, S-44 |

- **Quote check:** normalize Unicode (NFC) and whitespace on both sides before comparing. Otherwise the same sentence can fail because of a line break or a different character encoding form.
- **Overall comment:** a fixed sentence that names the highest and lowest scoring dimensions. A separate sentence covers the case where all scores are equal.
- **Installation:** the package list and pinned versions (NFR-11, S-42) belong to the setup procedure, not to a running component.

## 4. One interview, step by step

The draft set has five main questions: one self-introduction, two personalized questions, and two common questions (FR-8, D-05). The AI writes only the personalized questions. The others come from a content file.

```mermaid
sequenceDiagram
    actor S as Student
    participant W as Web UI
    participant C as Local server
    participant V as STT, TTS
    participant L as Local language model

    S->>W: Enter language, job, and cover letter
    W->>C: Start interview
    C->>L: Write personalized questions
    L-->>C: Questions with source sentences
    C->>C: Check the sentences are in the letter
    C->>C: Add questions from the content file
    C-->>W: First question

    loop Five main questions, up to one follow-up each (D-05)
        W->>C: Request question audio
        C->>V: Read the question
        V-->>C: Audio
        C-->>W: Audio (text only if it fails)
        alt Spoken answer
            S->>W: Record
            W->>C: Recorded audio
            C->>V: Transcribe
            V-->>C: Transcript
            C-->>W: Transcript
        else No microphone (D-03)
            S->>W: Type the answer
        end
        S->>W: Review, retry, or confirm
        W->>C: Confirmed text
        opt Answer to a main question
            C->>L: Find a missing situation, action, or result
            L-->>C: Follow-up or none
        end
        C-->>W: Follow-up, next question, or end
    end

    W->>C: Request report
    loop Each confirmed answer
        C->>L: Score and give feedback
        L-->>C: Scores, evidence, improvement
        C->>C: Check score range and quotes
    end
    C-->>W: Report
    S->>W: New interview or close the page
    W->>C: Delete session
```

Image version: [interview-flow.png](diagrams/interview-flow.png)

## 5. Session states

```mermaid
stateDiagram-v2
    state "Setup" as setup
    state "Preparing questions" as preparing
    state "Question" as question
    state "Answer" as answer
    state "Review" as review
    state "Scoring" as scoring
    state "Report" as report

    [*] --> setup
    setup --> preparing: start
    preparing --> question: questions ready
    preparing --> setup: failed, input kept
    question --> answer: begin answer
    answer --> review: finish answer
    review --> answer: retry
    review --> question: confirmed, more questions
    review --> scoring: confirmed, last question
    question --> scoring: end early, has answers
    question --> setup: end early, no answers
    scoring --> report: done
    scoring --> scoring: retry after failure
    report --> setup: new interview, data deleted
```

Image version: [session-states.png](diagrams/session-states.png)

Ending early follows the same rule from the Answer and Review states. An unconfirmed answer is discarded.

Reloading the page counts as closing it, so the session is deleted. During an interview, the browser asks for confirmation before the student leaves.

The session keeps only the data below, in memory (NFR-2, D-07).

| Data | Deleted |
| --- | --- |
| Interview language, job, cover letter | When a new interview starts or the page closes |
| Questions, source sentences, parent of each follow-up | When a new interview starts or the page closes |
| Confirmed answers, scores, report | When a new interview starts or the page closes |
| Recorded audio | Right after transcription |
| Question audio | When moving to the next question |

## 6. API (proposed)

The SRD leaves this open, so names and formats can change during development.

| Request | Purpose | Returns |
| --- | --- | --- |
| `GET /api/health` | Check models and speech tools | Ready or not, missing tools |
| `GET /api/content` | Read jobs and UI text | Jobs, text in three languages |
| `POST /api/extract-text` | Extract text from an uploaded file (D-04) | Editable text or a reason for rejection |
| `POST /api/sessions` | Start an interview and prepare the main questions | Session ID and first question, or `409` if an interview is in progress |
| `GET /api/sessions/{id}/questions/{q}/audio` | Question audio, also used for replay | Audio |
| `POST /api/sessions/{id}/transcripts` | Transcribe a recording without confirming it | Transcript |
| `POST /api/sessions/{id}/answers` | Confirm an answer, spoken or typed | Follow-up, next question, or end |
| `POST /api/sessions/{id}/report` | Start scoring, end early, or retry failed scoring. Includes the feedback language (D-02) | Accepted |
| `GET /api/sessions/{id}/report` | Check scoring progress. The page asks once per second | Current answer number or the report |
| `POST /api/sessions/{id}/end` | Delete the session | Nothing |

- Each confirmation includes the question number. If that question is already confirmed, the server returns the earlier result and saves nothing new (NFR-7).
- On `409`, the page asks whether to delete the current interview and start again. If the student agrees, it repeats the request with a replace flag. This also handles a session left behind by a browser crash.
- When ending early, the page requests a report if there are confirmed answers. Otherwise it deletes the session. No more questions are asked after a report request (FR-20).
- If a model result arrives after the session has changed, the server compares session IDs and discards it (S-41).
- All requests except scoring wait until the work is done. The page knows which request it sent, so it can show a message such as "Preparing your questions" right away (S-31).

## 7. When something fails

| Failure | Response | Related |
| --- | --- | --- |
| A model or speech tool is missing at startup | Name the missing tool and block the interview. Until speech is connected, a development setting makes the speech tools optional | S-04 |
| The cover letter is too long (D-04) | Do not start. Show the current and maximum length, and keep the text as entered | NFR-9 |
| A personalized question has a bad format or source | Try once more, then use a prepared common question | S-11, S-12 |
| No follow-up can be written | Continue without one | S-11 |
| Scoring fails for one answer | Mark that answer "Feedback unavailable" and show the rest | S-11 |
| The whole report fails | Keep the confirmed answers and offer a retry | S-11 |
| Transcription fails | Offer another attempt or typed entry (D-03) | S-21, S-23 |
| Question audio fails | Show the question as text and continue | S-22 |
| The server stops unexpectedly | The session is lost. On restart, delete leftover temporary files and begin again | S-46 |

## 8. Privacy and security

- The server listens only on `127.0.0.1`. It rejects a request if the Host is not this service, or if an Origin is present and is not this service. Browsers leave Origin out of same-origin `GET` requests, so a missing Origin alone is not an error there.
- The page shows cover letters and answers as plain text, never as HTML.
- Instructions inside a cover letter are passed to the model as data only. This cannot be blocked completely, so results are validated as well.
- Logs contain only the task name, time taken, and error type. We still need to check that the model runner does not log cover letters.
- **Temporary files:** FastAPI's usual upload method (`UploadFile`) writes large files to disk. To stay in memory, the server must read audio and files from the raw request body (D-07).
- The page sends a delete request when it closes, but this may not arrive if the browser crashes. The server therefore also deletes a session after a period without requests. The length is not decided (D-07).

## 9. Biggest speed risk

In the SRD's early trial, analyzing the answers to one question took 5–12 seconds. With five main questions, scoring alone would take about **25–60 seconds**, and longer if follow-ups are scored separately. The trial used six samples on an Apple M5 with 24 GB of memory. The presentation computer may differ.

1. Start simple. Score the answers one by one after the interview and show progress, such as "Scoring 3 of 5".
2. Measure on the presentation computer. If it is too slow, compare smaller models.
3. If it is still too slow, score earlier answers while the student is speaking. This competes with follow-up generation for the model, so it is not part of the first version.

We also need to check that the language and speech models fit in memory together (S-43, S-44).

## 10. Content and settings files

These can change without editing code (S-32, S-33, S-45).

```text
content/
  jobs/           one file per job (dev.json, marketing.json, sales.json)
  questions.json  self-introduction, common questions, and fallback questions
  rubric.json     scoring dimensions with anchors for 1, 3, and 5
  i18n/           UI text and overall comments (ko.json, en.json, vi.json)
config.json       model names, model context length, maximum cover letter length,
                  scoring settings, content location
```

The maximum cover letter length will be set after the model is chosen and measured in all three languages (D-04).

If we use Ollama, three defaults must change. These were checked on 2026-12-30 against the official documentation and the v0.40.26 source, but not yet tested on an installed copy.

| Default | Problem | Setting |
| --- | --- | --- |
| Reads up to 4,096 tokens at once (with less than 24 GB of GPU memory) | With the candidate `qwen2.5:7b`, longer text is cut without an error | Set `num_ctx` for the model. Send `truncate: false` and `shift: false` so that long text causes an error |
| Unloads the model 5 minutes after the last request | The next question is delayed | Load the model at startup and set `keep_alive` longer than an interview (S-43) |
| Offers cloud models that run on external servers | A cover letter could leave the computer | Set `OLLAMA_NO_CLOUD=1` and check that the log shows `Ollama cloud disabled: true` (NFR-1) |

## 11. Build order

This follows the milestones proposed in the BRD.

| Date | Connect |
| --- | --- |
| 2027-01-06 | Web UI, server, and language model. **Typed answers** from start to report |
| 2027-01-08 | STT and TTS |
| 2027-01-13 | Full spoken interview, follow-ups, score report |
| 2027-01-15 | Measure speed, scoring agreement, and speech recognition quality |

## 12. Open decisions that affect the structure

The team will settle these later. The last column shows what this document assumes until then.

| Decision | What it changes | Assumption here |
| --- | --- | --- |
| D-01 Vietnamese | Speech models, UI text | All three languages |
| D-02 Feedback language | Language sent with the report request, report screen | Not decided. If feedback follows the display language, decide whether switching languages on the report regenerates it |
| D-03 Typed answers | Answer screen | Included |
| D-04 Uploads and length | Input processor, settings | Uploads included, but nothing else depends on them. There is a maximum length, value not decided |
| D-05 Number and mix of questions | Interview controller | Five main questions, up to one follow-up each |
| D-06 Scoring | Rubric file, report builder | Four dimensions, 1–5 |
| D-07 Temporary files | API, speech service | Memory only |
| D-08 Webcam, interviewer expressions | Web UI, memory budget | Excluded |
| D-09 Computer and models (HTML UI and local AI are decided) | Model settings | FastAPI. Computer and models not decided |
