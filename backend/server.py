"""면접 서버. 실행: python backend/server.py, 그다음 http://localhost:8000 을 연다.

면접은 한 번에 하나만 진행하고, 내용은 메모리에만 둔다.
"""
import io
import json
import os
import random
import sys
import threading
import time
import zipfile
from pathlib import Path
from typing import Literal
from xml.etree import ElementTree

import uvicorn
from fastapi import Body, FastAPI, HTTPException, Request, Response
from fastapi.responses import JSONResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, Field

import config
import llm
import stt
import tasks
import tts

ROOT = Path(__file__).parent
QUESTIONS = json.loads((ROOT / "questions.json").read_text(encoding="utf-8"))
SERVER_PORT = int(os.environ.get("PORT", config.PORT))
# 로컬에서는 실제 실행 포트를 사용하고 Render에서는 해당 서비스의 HTTPS 주소만 허용한다.
render_host = os.getenv("RENDER_EXTERNAL_HOSTNAME", "").strip().lower()
if render_host:
    ALLOWED_ORIGINS = {render_host: f"https://{render_host}"}
else:
    ALLOWED_ORIGINS = {
        f"{host}:{SERVER_PORT}": f"http://{host}:{SERVER_PORT}"
        for host in ("localhost", "127.0.0.1")
    }

app = FastAPI(docs_url=None, redoc_url=None, openapi_url=None)
session = None           # 진행 중인 면접 하나
work = threading.Lock()  # 모델은 한 번에 한 가지 일만 한다


class Start(BaseModel):
    id: str = Field(min_length=8, max_length=64)  # 화면이 만든다. 준비 중에 닫아도 지울 수 있다
    lang: Literal["ko", "en", "vi"]
    job: Literal["dev", "marketing", "sales"]
    letter: str
    replace: bool = False


class Answer(BaseModel):
    q: int
    text: str


def fail(status, code):
    """화면은 code를 보고 화면 언어로 안내한다."""
    raise HTTPException(status, code)


def current(sid):
    if not session or session["id"] != sid:
        fail(404, "sessionGone")
    session["used"] = time.monotonic()
    return session


@app.middleware("http")
async def guard(request: Request, call_next):
    """다른 사이트가 이 서버를 부르지 못하게 한다. 같은 주소의 GET에는 Origin이 없을 수 있다."""
    host = request.headers.get("host", "").lower()
    expected_origin = ALLOWED_ORIGINS.get(host)
    origin = request.headers.get("origin")
    if expected_origin is None or (origin is not None and origin != expected_origin):
        return JSONResponse({"detail": "forbidden"}, 403)
    if int(request.headers.get("content-length") or 0) > config.MAX_UPLOAD:
        return JSONResponse({"detail": "fileSize"}, 413)
    response = await call_next(request)
    response.headers["Cache-Control"] = "no-store"
    return response


# ── 면접 시작과 끝 ──
@app.post("/api/sessions")
def start(data: Start):
    global session
    letter = data.letter.strip()
    if not letter:
        fail(422, "resumeError")
    if len(letter) > config.MAX_LETTER:
        fail(422, "letterLong")
    if session and not data.replace:
        fail(409, "busy")
    s = session = {"id": data.id, "lang": data.lang, "job": data.job, "used": time.monotonic(),
                   "steps": [], "todo": [], "state": "interview", "scored": 0}
    try:
        with work:
            made = [q["question"] for q in tasks.make_questions(data.lang, data.job, letter)]
    except llm.LLMDown as e:
        print(e)
        if session is s:
            session = None
        fail(503, "llmDown")
    if session is not s:
        fail(404, "sessionGone")
    text = QUESTIONS[data.lang]
    common, *spare = random.sample(text["experience"], len(text["experience"]))  # 공통 경험 질문은 매번 하나를 고른다
    made = (made + spare)[:2]  # 맞춤 질문이 모자라면 남은 공통 질문으로 채운다
    # 꼬리 질문은 경험을 묻는 질문에만 한다. 자기소개와 지원 이유에는 상황, 행동, 결과가 맞지 않는다
    s["todo"] = [{"n": n, "text": q, "follow": False, "experience": experience} for n, (q, experience) in enumerate(
        [(text["first"], False), (made[0], True), (made[1], True), (common, True), (text["motivation"], False)], 1)]
    return next_question(s)


def next_question(s):
    if not s["todo"]:
        return {"question": None}
    step = s["todo"].pop(0)
    s["steps"].append(step)
    last = not s["todo"] and not step["experience"]
    return {"question": {"q": len(s["steps"]) - 1, "n": step["n"], "text": step["text"],
                         "follow": step["follow"], "last": last}}


@app.post("/api/sessions/{sid}/end")
def end(sid: str):
    global session
    if session and session["id"] == sid:
        session = None
    return {}


# ── 답변 ──
@app.get("/api/sessions/{sid}/questions/{q}/audio")
def question_audio(sid: str, q: int):
    s = current(sid)
    if not 0 <= q < len(s["steps"]):
        fail(404, "question")
    with work:
        return Response(tts.speak(s["steps"][q]["text"], s["lang"]), media_type="audio/wav")


@app.post("/api/sessions/{sid}/transcripts")
def transcript(sid: str, audio: bytes = Body(media_type="application/octet-stream")):
    s = current(sid)
    try:
        with work:
            text = stt.transcribe(io.BytesIO(audio), s["lang"])
    except Exception as e:  # 깨진 녹음은 종류가 많아 한 가지로 안내한다
        print("STT 실패:", type(e).__name__)
        fail(422, "sttFailed")
    if not text:
        fail(422, "noSpeech")
    return {"text": text}


@app.post("/api/sessions/{sid}/answers")
def confirm(sid: str, data: Answer):
    s = current(sid)
    text = data.text.strip()
    if not text:
        fail(422, "typedEmpty")
    if len(text) > config.MAX_ANSWER:
        fail(422, "answerLong")
    with work:
        steps = s["steps"]
        if session is not s:
            fail(404, "sessionGone")
        if not 0 <= data.q < len(steps) or s["state"] != "interview":
            fail(409, "question")
        step = steps[data.q]
        if "reply" in step:  # 이미 확인한 답변이면 앞의 결과를 그대로 돌려준다
            return step["reply"]
        step["answer"] = text
        follow = ""
        if step["experience"]:
            try:
                follow = tasks.make_follow_up(s["lang"], step["text"], text)
            except llm.LLMError as e:
                print("꼬리 질문 없이 진행:", type(e).__name__)
        if session is not s:
            fail(404, "sessionGone")
        if follow:
            s["todo"].insert(0, {"n": step["n"], "text": follow, "follow": True, "experience": False})
        step["reply"] = next_question(s)
        return step["reply"]


# ── 리포트 ──
def confirmed(s):
    """확인한 답변을 질문별로 묶는다. 꼬리 질문은 원래 질문과 함께 채점한다."""
    groups = []
    for step in s["steps"]:
        if "answer" in step:
            if step["follow"]:
                groups[-1].append(step)
            else:
                groups.append([step])
    return groups


def score(s):
    for group in confirmed(s):
        step = group[0]
        with work:
            if session is not s:
                return
            if not step.get("review"):
                step["review"] = tasks.score_answer(
                    s["lang"], s["job"], [(one["text"], one["answer"]) for one in group], step["experience"])
        s["scored"] += 1
    s["state"] = "done" if any(group[0]["review"] for group in confirmed(s)) else "failed"


@app.post("/api/sessions/{sid}/report", status_code=202)
def start_report(sid: str):
    s = current(sid)
    with work:
        if s["state"] in ("scoring", "done"):
            return {}
        if not confirmed(s):
            fail(409, "noAnswers")
        s["state"], s["scored"] = "scoring", 0
    threading.Thread(target=score, args=(s,), daemon=True).start()
    return {}


@app.get("/api/sessions/{sid}/report")
def report(sid: str):
    s = current(sid)
    done = confirmed(s)
    result = {"state": s["state"], "scored": s["scored"], "total": len(done)}
    if s["state"] == "done":
        result["answers"] = [{**{key: step[key] for key in ("n", "text", "answer", "review")},
                              "follow_up": {key: more[0][key] for key in ("text", "answer")} if more else None}
                             for step, *more in done]
    return result


# ── 자기소개서 파일 ──
@app.post("/api/extract-text")
def extract_text(type: Literal["pdf", "docx"], data: bytes = Body(media_type="application/octet-stream")):
    if len(data) > 5 * 1024 * 1024:
        fail(413, "fileSize")
    try:
        text = read_pdf(data) if type == "pdf" else read_docx(data)
    except Exception as e:  # 깨진 파일은 종류가 많아 한 가지로 안내한다
        print("파일 읽기 실패:", e.__class__.__name__)
        fail(422, "fileBad")
    if not text.strip():
        fail(422, "fileEmpty")
    return {"text": text.strip()}


def read_pdf(data):
    from pypdf import PdfReader
    return "\n".join(page.extract_text() for page in PdfReader(io.BytesIO(data)).pages)


def read_docx(data):
    w = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"
    with zipfile.ZipFile(io.BytesIO(data)) as z:
        if z.getinfo("word/document.xml").file_size > 20 * 1024 * 1024:
            raise ValueError("압축을 풀면 너무 크다")
        body = ElementTree.fromstring(z.read("word/document.xml"))
    return "\n".join("".join(t.text or "" for t in p.iter(w + "t")) for p in body.iter(w + "p"))


def forget_idle():
    """브라우저가 갑자기 꺼져 남은 면접을 지운다."""
    global session
    while True:
        time.sleep(60)
        if session and time.monotonic() - session["used"] > config.IDLE_MINUTES * 60:
            session = None


app.mount("/", StaticFiles(directory=ROOT.parent / "frontend", html=True))

if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    threading.Thread(target=forget_idle, daemon=True).start()
    port = SERVER_PORT
    print(f"면접 서버 실행 중: {port}")
    uvicorn.run(app, host="0.0.0.0", port=port, log_level="warning")
