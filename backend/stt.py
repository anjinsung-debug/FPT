"""음성을 글로 (faster-whisper)."""
from functools import lru_cache

import config


@lru_cache
def load(size):
    from faster_whisper import WhisperModel
    return WhisperModel(size, device="cpu", compute_type="int8")


def transcribe(audio_path):
    """음성 파일을 글로 바꾼다."""
    segments, _ = load(config.STT[config.LANG]).transcribe(str(audio_path), language=config.LANG, beam_size=5)
    return " ".join(s.text.strip() for s in segments)
