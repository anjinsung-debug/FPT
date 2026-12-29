# AI Interview Simulator
## Business Requirements Document

### Project details

| Field | Details |
|---|---|
| Project name | AI Interview Simulator |
| Creator | AI Interview Simulator project team (five students). Individual author unspecified. |
| Document number | AIS-BRD-001 (proposed) |
| Date | 2026-12-29 |
| Version | 0.1 (consolidated draft) |
| Approval status | Awaiting team review |
| Program | Four weeks, with final presentation on 2027-01-22 |

## 1. Executive Summary Snapshot

AI Interview Simulator is a web application for university students preparing for company job interviews. A student provides a cover letter, selects a target role and language, and practices aloud with an AI interviewer. The interviewer asks questions about the student's experience and follows up on the answers. Students receive feedback on each answer and a final report that helps them decide what to improve first.

This BRD gives the project team, FPT mentor, and FPT supervisor a basis for agreeing on the first release, evaluating the demonstration, and deciding which features can wait. It connects student needs to requirements and proposed measures of success.

Students practicing alone may struggle to anticipate follow-up questions or judge their own answers. The team still needs to validate these problems with students. Its preliminary service review found similar features elsewhere. Local processing could help protect personal information and avoid per-interview fees, but the team has yet to establish a distinctive advantage.

**Release decision pending.** The working scope includes three languages and a typed fallback. The drafts disagree on whether Vietnamese and typed answers are mandatory. Section 3 records both positions. Appendix E lists the decisions needed before the team commits to the release.

## 2. Project Description

### 2.1 Purpose and goals

A student should be able to practice at any time without arranging a partner. The cover letter is the only application document the student needs to provide. The student also selects a job category and interview language.

| Problem | Hypothesis to validate | Goal | Desired outcome |
|---|---|---|---|
| P-1 | Students struggle to find someone to practice with. | G-1 | A student can complete a spoken mock interview alone at any time. |
| P-2 | Solo practice makes unexpected follow-up questions difficult to prepare for. | G-2 | The interviewer asks follow-up questions based on what the student actually said. |
| P-3 | Students have difficulty identifying weaknesses in their answers. | G-3 | After the interview, the student knows which answer to revise first and how to improve it. |

### 2.2 Users and stakeholders

| Stakeholder | Role and expectations |
|---|---|
| University students preparing for company jobs | Practice realistic spoken interviews and receive specific advice. The priority audience for Vietnamese support remains open. |
| Five-student project team | Cover project management (PM), business analysis (BA), development, and quality assurance (QA). Deliver a working first version within the program. |
| FPT mentor | Provide short Monday training sessions and Friday reviews. The Korean draft records requests for Vietnamese support and typed answers when the microphone fails. |
| FPT supervisor | Review progress on Wednesdays and clarify program requirements, technology restrictions, and evaluation criteria. |

## 3. Project Scope

### 3.1 First release

| Area | In scope for planning | Boundary or pending decision |
|---|---|---|
| Interview setup | Cover letter and three job categories — IT development, marketing, and sales and customer service | Sales and customer service form one category. More roles may follow later. |
| Language | Korean, English, and Vietnamese (BR-5) | Both feature lists include Vietnamese. The PDF also lists it as undecided. Confirm the intended users and release commitment. |
| Interview | Personalized questions read aloud, spoken answers transcribed to text, and answer-dependent follow-ups (BR-1 to BR-3) | The Korean draft requires typed fallback. The PDF lists it as an idea. Confirm whether it ships. |
| Review | Strengths and improvements for each answer, followed by a score report (BR-4) | Scores are for practice. The scoring rubric and validation targets remain open. |
| Deployment | A locally running web application using existing AI models on team laptops | Select and test the presentation computer before rehearsal. |

### 3.2 Proposed exclusions

| Item | First-release position |
|---|---|
| Webcam capture and facial expression assessment | Exclude both. The PDF leaves webcam use open, so the team must confirm this boundary. |
| Real-time changes to an interviewer avatar's facial expression | Defer pending review. The PDF lists this as undecided. |
| Account registration, login, and saved interview history | Exclude from the first release. Students review the current session only. |
| Predicting hiring outcomes | Exclude. The product supports practice and does not predict whether an applicant will pass. |
| Building or training an AI model | Use existing models as supplied. |

### 3.3 Delivery plan, costs, and constraints

The team will validate the problem through interviews and surveys, build a minimum viable product (MVP), test it with students, and revise it for the demonstration. Planned outputs include a working simulator, a scoring rubric, evaluation results, and a prepared presentation. Additional submission requirements and their deadlines are unknown.

The four-week program ends with the **2027-01-22 presentation**. Appendix D separates program dates from proposed development milestones. The team has five members, existing laptops, and no server budget. Other costs have yet to be estimated. The team selected local generative AI and plans to use speech recognition and speech synthesis. The supervisor must confirm any required or prohibited technologies, including restrictions on external AI services.

## 4. Business Drivers

| Driver | Why it matters | Related requirements |
|---|---|---|
| Access to practice | Students need repeated opportunities to speak without coordinating with another person. A microphone failure could interrupt a session. | BR-2 |
| Realistic preparation | Generic questions may overlook the applicant's experience. Unexpected follow-ups require students to explain their own answers. | BR-1, BR-3 |
| Actionable feedback | A student needs to recognize what worked, choose an answer to revise, and know what to change. | BR-4 |
| Language access | The employer's interview language may differ from the student's usual language. | BR-5 |
| Privacy and affordability | Cover letters and recordings can contain personal information. Local processing can limit disclosure and avoid per-interview service charges within the team's budget. | NFR-01 to NFR-03 |

## 5. Present Process

The following walkthrough describes the team's working assumptions. Student interviews and surveys will establish how often these situations occur.

| Step | Current practice | Limitation to investigate |
|---|---|---|
| 1. Prepare | The student selects a role and anticipates questions about their application. | Generic practice questions may miss relevant details. |
| 2. Practice | The student finds a partner or rehearses aloud alone. | Partner availability can limit practice time. |
| 3. Respond to follow-ups | A partner can probe an answer. A solo student has to anticipate the next question. | It is difficult to surprise oneself with a relevant follow-up. |
| 4. Review | The student relies on personal judgment or comments from a partner. | The student may finish without knowing which answer to improve first. |

## 6. Proposed Process

| Step | Student action | Simulator response |
|---|---|---|
| 1. Prepare | Provide a cover letter and select the role and interview language. | Generate questions grounded in the application and role. |
| 2. Practice | Listen to a question and answer aloud. | Read the question aloud and transcribe the answer. If approved, show the transcript for correction or another attempt and allow typing when the microphone fails. |
| 3. Respond to follow-ups | Explain or expand on a previous answer. | Ask a follow-up based on the answer. Use the corrected answer when the student has made a correction. |
| 4. Review | Review each answer and the final report before closing the session. | Identify strengths, suggest improvements, and present practice scores. Under the proposed privacy policy, delete the cover letter when the session ends. |

## 7. Functional Requirements

### 7.1 Business requirements

| ID | Requirement | Rationale |
|---|---|---|
| BR-1 | Tailor questions to the student's cover letter and target job. | Students need questions relevant to their own applications. |
| BR-2 | Accept spoken answers and provide a typed alternative if the microphone fails. | Students can practice speaking and continue through equipment problems. The fallback awaits approval. |
| BR-3 | Ask follow-up questions based on the student's answers. | Students can practice responding to unexpected questions. |
| BR-4 | Give feedback on every answer and present a final score report. | Students can identify strengths and decide what to change. |
| BR-5 | Offer interviews in Korean, English, and Vietnamese. | Students can practice in the employer's language. The Vietnamese commitment awaits confirmation. |

### 7.2 Priority scale

| Value | Status | Meaning |
|---|---|---|
| 1 | Immediate | Essential to project success. The product cannot fulfill its core purpose without it. |
| 2 | High | Important to success, though an initial MVP can run without it. |
| 3 | Moderate | Adds meaningful value and may follow the earliest MVP. |
| 4 | Low | Useful but has little effect on overall success. |
| 5 | Prospective | Outside the current scope and eligible for a future release. |

The tables preserve the team's numerical priorities from the 2026-12-29 Notion summary in the PDF, with 1 highest. The template supplies the labels above. **Unset** means the team recorded no rating. Priority describes implementation order here. Follow-ups and the report remain in the planned first release. “Raised by” identifies the documented stakeholder or source group. Individual names were unavailable.

### 7.3 RC1 — Interview setup and personalization

| ID | Requirement | Priority | Raised by | Traces to |
|---|---|---|---|---|
| FR-01 | Let the student select the interview language from Korean, English, and Vietnamese. Confirm Vietnamese scope. | Unset | Team and FPT mentor (Vietnamese) | BR-5 |
| FR-02 | Offer IT development, marketing, and sales and customer service as three selectable job categories. | Unset | Team | BR-1 |
| FR-03 | Accept a cover letter and generate questions using its content and the selected job. | 1 | Team | BR-1 |

### 7.4 RC2 — Spoken interaction and recovery

| ID | Requirement | Priority | Raised by | Traces to |
|---|---|---|---|---|
| FR-04 | Read each question aloud in the selected interview language. | Unset | Team | BR-2, BR-5 |
| FR-05 | Convert the student's spoken answer into text for follow-ups and feedback. | 1 | Team | BR-2 |
| FR-06 | Ask follow-up questions that refer to the content of a previous answer. | 2 | Team | BR-3 |
| FR-07 | Allow the student to type an answer when the microphone fails. Pending approval. | Unset | FPT mentor | BR-2 |
| FR-08 | Show the transcript before evaluation and allow the student to answer again or edit the text. Proposed safeguard. | Unset | Draft proposal | BR-2, BR-4 |

### 7.5 RC3 — Feedback and reporting

| ID | Requirement | Priority | Raised by | Traces to |
|---|---|---|---|---|
| FR-09 | Explain what went well and what to improve for every answer. | 1 | Team | BR-4 |
| FR-10 | Show a score report at the end of the interview. | 3 | Team | BR-4 |
| FR-11 | Label scores as practice guidance and explain that they cannot predict a hiring decision. Proposed safeguard. | Unset | Draft proposal | BR-4 |

## 8. Non-Functional Requirements

| ID | Requirement | Status and verification |
|---|---|---|
| NFR-01 | Run generative AI locally on the user's computer using existing models. Support the team's laptops without a paid server. | Team decision and operating constraint. Test on the selected hardware. |
| NFR-02 | Complete a spoken interview through the final report with the presentation computer disconnected from the internet. | Proposed demonstration criterion. Run SC-1, including speech recognition and synthesis. |
| NFR-03 | Keep cover letters and voice data on the user's computer. Delete the cover letter when the interview ends. | Proposed privacy safeguard. Check outbound transfers and local storage after the session. Confirm deletion rules for audio and transcripts separately. |
| NFR-04 | Keep delays short enough to sustain a spoken interview on the presentation computer. | Proposed. Measure waiting times for transcription, question generation, speech playback, and feedback before setting limits. |
| NFR-05 | Preserve the student's intended meaning across supported languages and minimize repeat attempts caused by transcription errors. | Proposed. Measure errors and retries separately by language under SC-4. |
| NFR-06 | Produce natural, understandable questions and feedback relevant to the application in each supported language. | Proposed. Compare equivalent inputs across languages and have a Vietnamese speaker review the output. |
| NFR-07 | Keep practice scores reasonably consistent with human ratings under the same rubric. | Proposed. Measure differences by scoring item under SC-3 before setting tolerances. |

## 9. Glossary

| Term | Meaning |
|---|---|
| AI | Artificial intelligence. The simulator uses existing models to generate interview questions and feedback. |
| BA / PM / QA | Business analyst, project manager, and quality assurance. |
| BRD / BR | Business Requirements Document and business requirement. |
| Cover letter | The student's written self-introduction for a job application, used to personalize questions. |
| Follow-up question | A question prompted by something the student said in an earlier answer. |
| FPT | The organization providing project mentoring and supervision. |
| IT | Information technology. |
| MVP | Minimum viable product, the earliest working version used to test the service with students. |
| P / G / SC | Problem, goal, and success criterion identifiers. |
| RC / FR / NFR | Requirement category, functional requirement, and non-functional requirement. |
| Scoring rubric | The criteria and rating guidance shared by human reviewers and the AI for evaluation. |
| SRD | System Requirements Document, the companion document covering system construction in this project. |
| STT | Speech-to-text, the conversion of a spoken answer into written text. |
| TTS | Text-to-speech, the conversion of a written question into spoken audio. |

## 10. References

### 10.1 Project materials

The first three files are the inputs to this BRD. File links are relative to the document folder. Other entries identify companion materials cited by the drafts. Their contents were not independently reviewed.

| Name | Location or source |
|---|---|
| English project draft, 2026-12-29 | [BRD.pdf](BRD.pdf) |
| Korean working draft | [brd.md](brd.md) |
| Business requirements template | [BRD-Template.md](BRD-Template.md) |
| Product requirements and feature list | [REQUIREMENTS.pdf](REQUIREMENTS.pdf) and [requirements.md](requirements.md) |
| System requirements | [SRD.pdf](SRD.pdf) |
| Clickable prototype | [prototype.html](prototype.html) |
| Korean PDF version | [BRD.ko.pdf](BRD.ko.pdf) |
| Team Notion project overview and priorities | Summarized in BRD.pdf as of 2026-12-29. No direct link supplied. |
| Program guide | Schedule reproduced in BRD.pdf, Section 10. No direct link supplied. |
| Team note on a possible FPT interview demo | Referenced in brd.md, Section 9. No direct link supplied. |

### 10.2 Services referenced in the preliminary review

| Name | Location |
|---|---|
| Saramin AI Mock Interview | [Saramin](https://m.saramin.co.kr/member/ai-interview) |
| Yoodli | [Interview preparation](https://yoodli.ai/use-cases/interview-preparation) |
| Big Interview | [Big Interview](https://www.biginterview.com/) |
| Interview Warmup | [Google](https://grow.google/interview-warmup) |

## 11. Appendix

### A. Proposed success criteria and validation plan

The team will use student interviews and surveys to check P-1 through P-3. The measures below are proposals. Run counts and sample sizes describe the study design. The team will set numerical success thresholds after baseline testing.

| ID | Success criterion | Measurement |
|---|---|---|
| SC-1 | A spoken interview runs from cover-letter entry to the final report without interruption. | Before rehearsal, QA runs three offline interviews on the presentation computer, one each in Korean, English, and Vietnamese. Record completion and where any interruption occurs. |
| SC-2 | Students find the feedback useful and know what to fix first. | Survey at least five university students after practice. Ask them to identify one answer to change and explain how they would change it. |
| SC-3 | AI scores are close to team members' scores. | Have the team and AI score the same 20–30 answers using one rubric. Record the average difference for each scoring item. |
| SC-4 | Speech recognition rarely forces students to repeat an answer. | Record the transcription error rate and frequency of “Answer again” separately for each language. |
| SC-5 | Questions reflect the cover letter and selected job. | Team members review questions generated from fictional cover letters and identify the details each question draws on. Compare equivalent versions of the same application in all three languages. |

### B. Preliminary service comparison and positioning

The English draft reports a web review on 2026-12-29. The team had not tried the services. These observations reflect that review and may need verification before publication.

| Service | Observations from the review |
|---|---|
| Saramin AI Mock Interview (Korea) | Generates questions from a résumé and job posting, asks follow-ups, and supplies a report. The review describes a paid service with a free trial. |
| Yoodli (United States) | Offers spoken role-play with follow-ups and emphasizes delivery feedback, including filler words and pace. |
| Big Interview (United States) | Provides AI feedback on recorded video answers and sells mainly to universities. |
| Interview Warmup (Google) | Transcribes spoken answers and provides basic insights without scores. |

Saramin already appeared to offer personalized questions, follow-ups, and a report. The team should try its free trial before claiming a unique feature. The team has yet to choose a primary audience or establish which of the following options competitors lack.

| Candidate | Student benefit | Dependency or trade-off |
|---|---|---|
| FPT-specific preparation | Practice with FPT's values, scoring criteria, and real interview questions. | FPT must supply the relevant materials. |
| Interview and feedback in different languages | A Vietnamese student could interview in Korean and read feedback in Vietnamese. | A qualified reviewer must check Vietnamese output. This goes beyond selecting an interview language. |
| Local operation | Keep the cover letter and voice on the computer and avoid a fee for each interview. | Local AI is planned. Verify the full speech and feedback process offline. |
| Alternative practice format | The student could act as interviewer and score AI answers, or retry immediately after feedback and compare scores. | Both options require extra development time. Choose at most one. |

### C. Risks and proposed responses

| Risk | Potential effect | Proposed response |
|---|---|---|
| Local models may be slower or less capable than large online models. | Generic or inaccurate questions and feedback, or long pauses during the demo. | Start with a small model, structure tasks narrowly, select the demo computer early, and measure response times on it. |
| STT may misrecognize Korean, Vietnamese, or accented English. | Feedback and scores may reflect words the student never said. | Show the transcript, allow retries or edits, consider a typed fallback, and measure errors by language. |
| Vietnamese questions, speech recognition, and wording remain unverified. | Students may encounter inaccurate or unnatural language during practice or the demonstration. | Compare the same application in all three languages. Ask a Vietnamese-speaking student or mentor to review the text and spoken interaction. |
| Cover letters may contain personal information. | Application details could be disclosed or remain on a shared computer. | Keep input local, delete the letter at session end, and verify cleanup. |
| The team found no public set of Korean or Vietnamese interview answers with human scores. | Students may distrust the ratings or treat them as hiring predictions. | Compare team and AI ratings on 20–30 answers and label scores as practice guidance. |
| Webcam or animated interviewer features consume limited development time. | Core interview features may be unfinished. | Resolve scope by the first supervisor review on 2027-01-06. |

### D. Program schedule and proposed milestones

The Korean draft left dates open. The program events below come from the guide as recorded in the English draft. The delivery milestones are proposals for team review.

| Date | Scheduled program event | Proposed work due by this date |
|---|---|---|
| 2026-12-30 (Wed) | Project kick-off and planning | — |
| 2027-01-04 (Mon) | Short training with FPT mentor | — |
| 2027-01-06 (Wed) | Midweek supervisor review | Resolve open decisions, draft the rubric, and complete an end-to-end typed interview. The typed prototype can test the workflow while release scope is pending. |
| 2027-01-08 (Fri) | End-of-week mentor review | Integrate STT and TTS and collect answers for evaluation. |
| 2027-01-11 (Mon) | Short training with FPT mentor | — |
| 2027-01-13 (Wed) | Midweek supervisor review | Complete a spoken interview with follow-ups and a working score report. |
| 2027-01-15 (Fri) | End-of-week mentor review | Measure scoring agreement and speech recognition quality. Run a student trial. |
| 2027-01-21 (Thu) | Presentation rehearsal | Finish fixes and prepare the demonstration and presentation. |
| 2027-01-22 (Fri) | Final presentation | — |

### E. Open decisions and kick-off questions

**Team decisions**

- [ ] Choose a distinguishing benefit and define the primary student audience.
- [ ] Decide whether Vietnamese is intended for Vietnamese students, Korean students, or both, and whether it is mandatory for release.
- [ ] Confirm typed fallback, transcript correction, webcam use, facial assessment, and real-time interviewer expressions. Approve the remaining exclusions in Section 3.
- [ ] Agree on the success criteria and scoring rubric. Set target values after baseline measurements.
- [ ] Confirm internal milestone dates, submission deadlines, and the presentation computer.
- [ ] Select the demonstration company and role. An FPT interview is one suggested scenario.

**Questions for the FPT mentor and supervisor at kick-off**

1. How will the project be evaluated? How much weight will originality, completeness, and the development process carry?
2. Are any technologies required or prohibited? Are external AI services permitted?
3. Can FPT provide interview questions, scoring criteria, company values, or a description of the candidates it seeks?
4. What must the team submit in addition to the presentation, and when is each item due?
