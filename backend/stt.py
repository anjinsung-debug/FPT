"""음성을 글로 (faster-whisper)."""
from functools import lru_cache

import config


@lru_cache
def load(size):
    from faster_whisper import WhisperModel
    return WhisperModel(size, device="cpu", compute_type="int8")


def transcribe(audio, lang):
    """음성 파일 경로나 파일 객체를 글로 바꾼다. 말소리가 없으면 빈 글을 돌려준다."""
    segments, _ = load(config.STT[lang]).transcribe(audio, language=lang, beam_size=5, vad_filter=True)
    return " ".join(s.text.strip() for s in segments).strip()
