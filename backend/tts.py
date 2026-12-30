"""글을 음성으로 (Supertonic, Piper)."""
import wave
from functools import lru_cache

import config


@lru_cache
def load(engine, voice):
    if engine == "supertonic":
        from supertonic import TTS as Supertonic
        return Supertonic()
    from huggingface_hub import hf_hub_download
    from piper_tts import PiperVoice
    repo = "rhasspy/piper-voices"
    settings = hf_hub_download(repo, voice + ".json")
    return PiperVoice.load(hf_hub_download(repo, voice), settings)


def speak(text, path):
    """글을 음성 파일(wav)로 만든다."""
    engine, voice = config.TTS[config.LANG]
    tts = load(engine, voice)
    if engine == "supertonic":
        audio, _ = tts.synthesize(text, tts.get_voice_style(voice), lang=config.LANG)
        tts.save_audio(audio, str(path))
    else:
        with wave.open(str(path), "wb") as f:
            tts.synthesize_wav(text, f)
