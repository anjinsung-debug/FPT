# AI Interview Simulator

대학생을 위한 회사 취업 면접 시뮬레이터입니다. AI와 음성은 모두 내 컴퓨터에서 작동합니다.

## AI 면접 실행 방법

1. [Ollama](https://ollama.com)를 설치하고 언어 모델을 받습니다 (약 3.3GB).
2. Python 가상환경을 만들고 패키지를 설치합니다. Python 3.14에서 확인했습니다.
3. Ollama를 켜 둔 채 서버를 실행하고 http://localhost:8000 을 엽니다.

```powershell
ollama pull qwen3.5:4b
python -m venv .venv
.venv\Scripts\python -m pip install -r backend\requirements.txt
.venv\Scripts\python backend\server.py
```

음성 모델은 처음 쓸 때 자동으로 내려받습니다. 채점은 질문 하나에 1분 넘게 걸릴 수 있습니다. 채점 기준은 `backend/tasks.py`의 `CHECKS`에 있습니다. 점수는 연습용 참고 점수이고, AI가 쓴 예시 답변에는 사실이 아닌 내용이 섞일 수 있습니다.

모델 없이 면접 규칙만 확인하려면 `python backend/test_server.py`를 실행합니다.

## 프로토타입 실행 방법

AI 없이 화면만 보는 클릭 프로토타입입니다. 질문, 답변, 점수는 모두 예시이고, 설치할 프로그램이 없습니다. Chrome이나 Edge 같은 최신 브라우저만 있으면 됩니다.

### 방법 1. 내려받아 열기

1. 이 페이지에서 **Code → Download ZIP**을 누릅니다.
2. 압축을 풉니다.
3. `frontend/prototype.html`을 더블클릭합니다.

### 방법 2. Git으로 받기

```bash
git clone https://github.com/anjinsung-debug/FPT.git
cd FPT
```

그다음 `frontend/prototype.html`을 브라우저로 엽니다.

| 운영체제 | 명령어 |
|---|---|
| Windows | `start frontend\prototype.html` |
| macOS | `open frontend/prototype.html` |
| Linux | `xdg-open frontend/prototype.html` |

## 프로토타입 사용 방법

1. 면접 언어(한국어, 영어, 베트남어)와 희망 직무(IT 개발, 마케팅, 영업·고객 응대)를 고릅니다.
2. 자기소개서를 붙여넣거나 **파일 올리기**(TXT, PDF, DOCX, 5MB 이하) 또는 **예시 넣기**를 누릅니다. 프로토타입은 TXT만 내용을 읽습니다.
3. **면접 시작**을 누릅니다.
4. 질문마다 **답변 시작 → 답변 마치기 → 다음 질문** 순서로 진행합니다. 질문 2 다음에는 꼬리 질문이 한 번 나옵니다.
5. 마지막 질문에서 **리포트 보기**를 누르면 결과가 나옵니다.

화면 언어는 위쪽의 **한국어 / English / Tiếng Việt** 버튼으로 언제든 바꿀 수 있습니다. 면접 중에 바꿔도 진행 상황은 유지됩니다. 질문은 처음에 고른 면접 언어로 나옵니다.

**면접 끝내기**를 누르면 중간에 끝낼 수 있습니다. 그때까지 확인한 답변만 리포트에 나옵니다.

## 파일

| 파일 | 내용 |
|---|---|
| `frontend/prototype.html` | 화면, 스타일, 동작, 세 언어의 문구가 모두 들어 있는 프로토타입 |
| `frontend/prototype-a-docs.html` | 문서(SRS v0.2) 기준 프로토타입 A |
| `frontend/index.html` | 프로토타입 A를 서버와 연결한 실제 면접 화면 |
| `backend/server.py` | 면접 서버. 모델은 `backend/config.py`에서 바꿉니다 |
| `backend/main.py` | 터미널에서 모델을 비교하는 코드 |
| [`docs/brd.md`](docs/brd.md) | 왜 만드는지, 목표와 범위 |
| [`docs/requirements.md`](docs/requirements.md) | 요구사항 명세서: 항목별 완료 조건과 우선순위 |
| [`docs/srs.md`](docs/srs.md) | 기능별 동작, 오류 처리, 확인 기준 |
| [`docs/architecture.md`](docs/architecture.md) | 시스템 아키텍처 명세서와 다이어그램 (영어) |
| [`docs/tech-stack.md`](docs/tech-stack.md) | 기술 스택: 정한 것과 후보, 라이선스 (영어) |
