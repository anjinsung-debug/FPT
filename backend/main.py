"""터미널에서 모델을 비교한다. 실행: python backend/main.py (면접 화면은 server.py)"""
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


def save_speech(text, name):
    path = config.OUT / f"{config.LANG}_{name}.wav"
    path.write_bytes(tts.speak(text, config.LANG))
    return path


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
        print("  예시 원문:", SAMPLE[config.LANG]["answer"])
        path = timed("예시 답변 음성 만들기", save_speech, SAMPLE[config.LANG]["answer"], name)
    elif not path.is_file():
        print("  파일을 찾을 수 없습니다.")
        return get_answer(name)
    text = timed(f"STT {config.STT[config.LANG]}", stt.transcribe, str(path), config.LANG)
    print("  받아 적은 글:", text)
    return text


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    config.OUT.mkdir(exist_ok=True)
    lang, job, letter = config.LANG, SAMPLE[config.LANG]["job"], SAMPLE[config.LANG]["letter"]
    print(f"언어 {lang} | LLM {config.LLM} | STT {config.STT[lang]} | TTS {config.TTS[lang][0]}\n")

    print("[모델 불러오기]")
    timed("TTS", tts.load, *config.TTS[lang])
    timed("STT", stt.load, config.STT[lang])
    timed("LLM", llm.ask, "Reply with ok.", tasks.obj(ok=tasks.FLAG))

    print("\n[맞춤 질문]")
    questions = timed("질문 만들기", tasks.make_questions, lang, job, letter)
    for q in questions:
        print(f"  - {q['question']}\n    근거: {q['quote']}")

    for i, q in enumerate(questions[:config.N_QUESTIONS], 1):
        print(f"\n[질문 {i}] {q['question']}")
        timed("질문 음성 만들기", save_speech, q["question"], f"question{i}")
        answer = get_answer(f"answer{i}")

        print("\n[꼬리 질문]")
        print(" ", timed("꼬리 질문 판단", tasks.make_follow_up, lang, q["question"], answer) or "(없음)")

        print("\n[채점]")
        report = timed("채점", tasks.score_answer, lang, job, [(q["question"], answer)])
        if not report:
            print("  채점하지 못했습니다.")
            continue
        for name in tasks.CHECKS:
            print(f"  {name}: {report[name]['score']}점 {report[name]['checks']}, {report[name]['evidence'] or '(답변에 없는 근거라 뺌)'}")
        print("  잘한 점:", report["strength"])
        print("  고칠 점:", report["improvement"], f"[{report['weak_part']}]")
        print("  더 나은 예시:", report["example"])

    print(f"\n음성 파일: {config.OUT}")


if __name__ == "__main__":
    try:
        main()
    except llm.LLMError as e:
        sys.exit(str(e))
