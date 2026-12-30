"""면접 진행. 실행: python backend/main.py"""
import sys
import time
from pathlib import Path

import config
import llm
import stt
import tasks
import tts
from samples import SAMPLE


def timed(label, fn, *args):
    start = time.perf_counter()
    result = fn(*args)
    print(f"  ⏱ {label}: {time.perf_counter() - start:.1f}초")
    return result


def get_answer(name):
    """글을 입력하거나 녹음 파일 경로를 넣는다. 그냥 Enter를 누르면 예시 답변을 음성으로 만들어 쓴다."""
    try:
        typed = input("답변 (글 / 녹음 파일 경로 / Enter=예시): ").strip().strip('"')
    except EOFError:
        typed = ""
        print()
    if typed and Path(typed).suffix.lower() not in {".wav", ".mp3", ".m4a", ".webm", ".ogg"}:
        return typed
    path = Path(typed)
    if not typed:
        path = config.OUT / f"{config.LANG}_{name}.wav"
        print("  예시 원문:", SAMPLE[config.LANG]["answer"])
        timed("예시 답변 음성 만들기", tts.speak, SAMPLE[config.LANG]["answer"], path)
    elif not path.is_file():
        print("  파일을 찾을 수 없습니다.")
        return get_answer(name)
    text = timed(f"STT {config.STT[config.LANG]}", stt.transcribe, path)
    print("  받아 적은 글:", text)
    return text


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    config.OUT.mkdir(exist_ok=True)
    job, letter = SAMPLE[config.LANG]["job"], SAMPLE[config.LANG]["letter"]
    print(f"언어 {config.LANG} | LLM {config.LLM} | STT {config.STT[config.LANG]} | TTS {config.TTS[config.LANG][0]}\n")

    print("[모델 불러오기]")
    timed("TTS", tts.load, *config.TTS[config.LANG])
    timed("STT", stt.load, config.STT[config.LANG])
    timed("LLM", llm.ask, "Reply with ok.", tasks.obj(ok=tasks.FLAG))

    print("\n[맞춤 질문]")
    questions = timed("질문 만들기", tasks.make_questions, job, letter)
    for q in questions:
        print(f"  - {q['question']}\n    근거: {q['quote']} ({'원문에 있음' if tasks.is_quoted(q['quote'], letter) else '원문에 없음!'})")

    for i, q in enumerate(questions[:config.N_QUESTIONS], 1):
        print(f"\n[질문 {i}] {q['question']}")
        timed("질문 음성 만들기", tts.speak, q["question"], config.OUT / f"{config.LANG}_question{i}.wav")
        answer = get_answer(f"answer{i}")

        print("\n[꼬리 질문]")
        check = timed("꼬리 질문 판단", tasks.make_follow_up, q["question"], answer)
        print(f"  상황 {check['situation']} / 행동 {check['action']} / 결과 {check['result']}")
        print("  꼬리 질문:", check["follow_up"] or "(없음)")

        print("\n[채점]")
        report = timed("채점", tasks.score_answer, job, q["question"], answer)
        for name in tasks.SCORES:
            item = report[name]
            mark = "" if tasks.is_quoted(item["evidence"], answer) else " (답변에 없는 근거!)"
            print(f"  {name}: {item['score']}점, {item['evidence']}{mark}")
        print("  잘한 점:", report["strength"])
        print("  고칠 점:", report["improvement"])

    print(f"\n음성 파일: {config.OUT}")


if __name__ == "__main__":
    main()
