# Tech Stack

This lists the tools for the first release and how settled each one is. See [System Architecture](architecture.md) for how they connect.

- **Decided:** the team is building on this.
- **Proposed:** the architecture assumes this, but it can still change.
- **Candidate:** we need to test it before choosing.

Versions and licenses were checked on 2026-12-30. Nothing except the HTML prototype has been installed or tested yet.

## Summary

| Area | Choice | Status | Why |
| --- | --- | --- | --- |
| AI approach | Local models only, no external AI API | **Decided** | Keeps cover letters and answers on the computer, with no fee per interview |
| Web UI | HTML, CSS, and JavaScript, building on `prototype.html` | **Decided** | Screens, three languages, and the 375 px layout already exist |
| Recording and playback | Browser features (`getUserMedia`, `MediaRecorder`, `<audio>`) | Proposed | No extra library needed |
| Server | Python with FastAPI | Proposed | The AI and speech candidates can all be used from Python |
| Language model runner | Ollama | Candidate | Runs models locally and can return structured JSON |
| Language model | `qwen2.5:7b` | Candidate | Used in the SRD's early trial |
| Speech to text (STT) | faster-whisper with a multilingual Whisper model | Candidate | One model covers Korean, English, and Vietnamese, and it accepts audio from memory |
| Text to speech (TTS) | Piper | Candidate | Runs locally and lists voices for all three languages |
| Text from PDF and DOCX | pypdf, python-docx | Candidate | Only needed if uploads are approved (D-04) |
| Storage | Server memory only, no database | Proposed | Interview history is out of scope (D-07) |
| Content and settings | JSON files | Proposed | Jobs, questions, and UI text can change without code edits |
| Browsers | Current Chrome and Edge | Proposed | Target set in the SRS (NFR-4) |

## Versions and licenses

| Tool | Latest version | License | Note |
| --- | --- | --- | --- |
| [FastAPI](https://github.com/fastapi/fastapi) | 0.170.3 | MIT | Needs Python 3.11 or later |
| [Ollama](https://github.com/ollama/ollama) | 0.40.26 | MIT | Three defaults must change. See [section 10](architecture.md#10-content-and-settings-files) of the architecture |
| [faster-whisper](https://github.com/SYSTRAN/faster-whisper) | 1.2.1 | MIT | Model size not chosen |
| [Piper](https://github.com/OHF-Voice/piper1-gpl) | 1.9.3 | GPL-3.0 | Use this repository. The older `rhasspy/piper` is archived |
| [pypdf](https://github.com/py-pdf/pypdf) | 7.4.2 | BSD 3-Clause | Does not read text from scanned pages |
| [python-docx](https://github.com/python-openxml/python-docx) | Not checked | MIT | |

These are the latest releases, not versions we have tested together. The team will pin exact versions after a successful install (S-42).

### Models and voices

| Model or voice | Size | License | Note |
| --- | --- | --- | --- |
| `qwen2.5:7b` | 4.7 GB | Apache 2.0 | |
| `qwen2.5:3b` | 1.9 GB | Qwen Research License | Smaller option for slower computers. Read the license before using it beyond this course project |
| Piper Korean voice `ko_KR-kss-medium` | 63 MB | Training data: CC BY-NC-SA 4.0 | Non-commercial data |
| Piper Vietnamese voice `vi_VN-vais1000-medium` | 63 MB | Training data: CC BY 4.0 | Attribution required |
| Piper English voice | Not chosen | Depends on the voice | Check its model card |

The SRD says a Korean Piper voice was not confirmed. One is now listed, but nobody on the team has judged its quality.

## Still to choose

- **Presentation computer.** Speed and memory limits depend on it (D-09).
- **Language model and Whisper model size.** Compare speed and quality in all three languages on that computer.
- **Voices.** Ask a fluent speaker of each language to listen before we commit (D-01).
- **Python version.** Pick one that every chosen package supports.

## Not used in the first release

- External AI services such as the OpenAI API
- Streamlit
- A database, user accounts, or cloud hosting
- Model training or fine-tuning
