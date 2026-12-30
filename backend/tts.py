"""글을 음성으로 (Supertonic, Piper)."""
import io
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


def speak(text, lang):
    """글을 읽은 wav 음성을 bytes로 돌려준다."""
    engine, voice = config.TTS[lang]
    tts = load(engine, voice)
    out = io.BytesIO()
    if engine == "supertonic":
        import soundfile
        audio, _ = tts.synthesize(text, tts.get_voice_style(voice), lang=lang)
        soundfile.write(out, audio.squeeze(), tts.sample_rate, format="WAV")
    else:
        with wave.open(out, "wb") as f:
            tts.synthesize_wav(text, f)
    return out.getvalue()
