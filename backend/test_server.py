"""모델 없이 면접 규칙을 확인한다. 실행: python backend/test_server.py"""
import io
import sys
import time
import zipfile

from fastapi import HTTPException

import llm
import server
import tasks
from server import Answer, Start

LETTER = "앱을 만들었습니다. 서버 오류를 고쳤습니다."
calls, prompts = {"questions": 0}, []
picked = [1, 2]  # AI가 고른 자기소개서 문장 번호
follow, broken = "수치를 말해주세요.", False


def fake_ask(prompt, schema, retry=False):
    keys = schema["properties"]
    if broken:
        raise llm.LLMDown("꺼짐")
    if "questions" in keys:
        calls["questions"] += 1
        return {"questions": [{"sentence": n, "question": f"맞춤 {i}"} for i, n in enumerate(picked)]}
    if "follow_up" in keys:
        return dict(situation=True, action=True, result=not follow, follow_up=follow or "무시")
    if "topic" in keys:
        prompts.append(prompt)
        return {key: 1 for key in keys}
    return {"evidence": {name: "지어낸 말" for name in tasks.CHECKS}, "strength": "a", "phrase_to_fix": "답변", "improvement": "b", "example": "c"}


llm.ask = fake_ask


def begin(sid="session-1", **more):
    return server.start(Start(id=sid, lang="ko", job="dev", letter=LETTER, **more))["question"]


def reply(q, text="답변입니다", sid="session-1"):
    return server.confirm(sid, Answer(q=q, text=text))["question"]


def code(fn, *args, **more):
    try:
        fn(*args, **more)
    except HTTPException as e:
        return e.detail
    return None


def wait_report(sid="session-1"):
    server.start_report(sid)
    for _ in range(200):
        r = server.report(sid)
        if r["state"] != "scoring":
            return r
        time.sleep(0.01)


# 질문 5개, 경험을 묻는 질문에만 꼬리 질문이 한 번씩
q, asked = begin(), []
while q:
    asked.append((q["n"], q["follow"], q["last"]))
    q = reply(q["q"])
assert asked == [(1, False, False), (2, False, False), (2, True, False), (3, False, False), (3, True, False),
                 (4, False, False), (4, True, False), (5, False, True)], asked

# 같은 답변을 두 번 보내면 앞의 결과가 나오고 새로 저장하지 않는다
assert reply(1, "다른 답변")["text"] == follow
assert server.session["steps"][1]["answer"] == "답변입니다"

# 답변에 없는 인용은 지우고 점수는 남긴다
r = wait_report()
assert r["state"] == "done" and r["total"] == 5
assert r["answers"][0]["review"]["logic"] == {"score": 3, "checks": [1, 1], "evidence": ""}
assert r["answers"][0]["review"]["weak_part"] == "답변"
# 꼬리 질문은 원래 질문과 함께 채점하고, 자기소개와 지원 이유는 성과 대신 근거를 본다
assert [bool(a["follow_up"]) for a in r["answers"]] == [False, True, True, True, False]
assert ["follow_up_answer" in p for p in prompts] == [False, True, True, True, False]
assert [tasks.BASIS in p for p in prompts] == [True, False, False, False, True]
# 인용은 띄어쓰기가 달라도 찾아서 원문 그대로 돌려준다
assert tasks.find_quote("“2 시간으로  늘렸습니다.”", "세션을 2시간으로\n늘렸습니다.") == "2시간으로\n늘렸습니다"
assert tasks.find_quote("", "글") == tasks.find_quote(" . ", "글.") == tasks.find_quote("없는 말", "글") == ""
# 점수는 1 + 두 확인의 합이고, 질문과 다른 이야기면 1점과 최대 3점
levels = dict(relevance=[2, 1], specificity=[2, 2], logic=[0, 0], job_fit=[2, 0])
assert tasks.to_scores(levels) == dict(relevance=4, specificity=5, logic=1, job_fit=3)
assert tasks.to_scores({**levels, "relevance": [0, 2]}) == dict(relevance=1, specificity=3, logic=1, job_fit=3)
assert code(reply, 7) == "question"  # 리포트를 시작한 뒤에는 답변을 받지 않는다

# 진행 중이면 묻고, 바꾸겠다고 하면 새로 시작한다. 예전 면접은 쓸 수 없다
assert code(begin, "session-2") == "busy"
begin("session-2", replace=True)
assert code(server.report, "session-1") == "sessionGone"

# 도중에 끝내면 확인한 답변만 채점한다
follow = ""
assert code(server.start_report, "session-2") == "noAnswers"
assert reply(0, sid="session-2")["n"] == 2
assert reply(1, sid="session-2")["n"] == 3  # 빠진 것이 없으면 꼬리 질문도 없다
assert wait_report("session-2")["total"] == 2

# 채점이 모두 실패하면 답변을 남기고 다시 시도할 수 있다
begin("session-3", replace=True)
reply(0, sid="session-3")
broken = True
assert wait_report("session-3")["state"] == "failed"
broken = False
assert wait_report("session-3")["state"] == "done"

# 없는 문장 번호를 고르면 한 번 더 시도하고 준비한 질문으로 채운다
picked, calls["questions"] = [1, 3], 0
begin("session-4", replace=True)
assert calls["questions"] == 2
texts = [s["text"] for s in server.session["todo"]]
assert texts[0] == "맞춤 0" and {*texts[1:3]} < {*server.QUESTIONS["ko"]["experience"]}, texts  # 서로 다른 공통 질문

# 두 질문이 같은 경험을 물으면 한 번 더 만들고, 그래도 같으면 그대로 쓴다
picked, calls["questions"] = [1, 1], 0
begin("session-4", replace=True)
assert calls["questions"] == 2
assert [s["text"] for s in server.session["todo"][:2]] == ["맞춤 0", "맞춤 1"]

# Ollama가 꺼져 있으면 면접을 남기지 않는다
broken = True
assert code(begin, "session-5", replace=True) == "llmDown" and server.session is None
broken = False

# 질문을 준비하는 동안 화면을 닫으면 결과를 버린다
real = tasks.make_questions
tasks.make_questions = lambda *a: server.end("session-6") or []
assert code(begin, "session-6") == "sessionGone" and server.session is None
tasks.make_questions = real

# 입력 확인
assert code(server.start, Start(id="session-7", lang="ko", job="dev", letter=" ")) == "resumeError"
assert code(server.start, Start(id="session-7", lang="ko", job="dev", letter="가" * 5001)) == "letterLong"

# 파일 읽기
w = 'xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main"'
buffer = io.BytesIO()
with zipfile.ZipFile(buffer, "w") as z:
    z.writestr("word/document.xml", f"<w:document {w}><w:body><w:p><w:r><w:t>안녕</w:t></w:r></w:p><w:tbl><w:p><w:r><w:t>표 안</w:t></w:r></w:p></w:tbl></w:body></w:document>")
assert server.extract_text("docx", buffer.getvalue()) == {"text": "안녕\n표 안"}
assert code(server.extract_text, "docx", b"x") == code(server.extract_text, "pdf", b"x") == "fileBad"

sys.stdout.reconfigure(encoding="utf-8")
print("모두 통과")
