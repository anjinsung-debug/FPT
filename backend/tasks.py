"""AI가 하는 일: 맞춤 질문, 꼬리 질문, 채점."""
import unicodedata

import config
from llm import ask

SCORES = ["relevance", "specificity", "logic", "job_fit"]


def obj(**properties):
    return {"type": "object", "properties": properties, "required": list(properties)}


TEXT, FLAG = {"type": "string"}, {"type": "boolean"}


def make_questions(job, letter):
    schema = obj(questions={"type": "array", "minItems": 2, "maxItems": 2,
                            "items": obj(quote=TEXT, question=TEXT)})
    return ask(
        f"You are a job interviewer for a {job} position. Write exactly 2 interview questions "
        f"in {config.LANG_NAME[config.LANG]} about the experiences in the cover letter. Be polite and natural. "
        "Each question asks one thing. For each, copy the sentence it is based on "
        "from the cover letter into quote, word for word. Do not invent facts.\n\n"
        f"<cover_letter>\n{letter}\n</cover_letter>", schema)["questions"]


def make_follow_up(question, answer):
    schema = obj(situation=FLAG, action=FLAG, result=FLAG, follow_up=TEXT)
    return ask(
        "Check whether the interview answer states a situation, an action the speaker took, "
        "and a concrete result (a number or a verifiable fact). If something is missing, write one short "
        f"follow-up question in {config.LANG_NAME[config.LANG]} that asks for it, without hints or judgment. "
        "If nothing is missing, leave follow_up empty.\n\n"
        f"<question>\n{question}\n</question>\n<answer>\n{answer}\n</answer>", schema)


def score_answer(job, question, answer):
    item = obj(evidence=TEXT, score={"type": "integer", "minimum": 1, "maximum": 5})
    schema = obj(**{name: item for name in SCORES}, strength=TEXT, improvement=TEXT)
    return ask(
        f"Score this interview answer for a {job} position from 1 to 5 on each item.\n"
        "relevance: it answers the question asked. specificity: situation, action and result are clear. "
        "logic: the flow is natural and reasons are given. job_fit: it shows something the job needs.\n"
        "1 = missing, 3 = present but vague, 5 = concrete and supported by facts.\n"
        "For evidence, copy a phrase from the answer word for word. "
        f"Write strength and improvement in {config.LANG_NAME[config.LANG]}, one sentence each, specific to this answer.\n\n"
        f"<question>\n{question}\n</question>\n<answer>\n{answer}\n</answer>", schema)


def is_quoted(quote, source):
    """인용문이 원문에 그대로 있는지 확인한다 (줄바꿈과 글자 저장 방식 차이는 무시)."""
    clean = lambda s: " ".join(unicodedata.normalize("NFC", s).split()).strip(" .\"'“”")
    return bool(clean(quote)) and clean(quote) in clean(source)
