"""설정. 모델을 바꿀 때는 이 파일만 고친다."""
from pathlib import Path

LANG = "ko"            # 면접 언어: ko, en, vi
LLM = "qwen3.5:4b"     # 언어 모델. 예: "qwen2.5:7b" (먼저 ollama pull 필요)
STT = {"ko": "small", "en": "small", "vi": "medium"}  # Whisper 크기
TTS = {                # (프로그램, 음성)
    "ko": ("supertonic", "F1"),
    "en": ("supertonic", "F1"),
    "vi": ("piper", "vi/vi_VN/vais1000/medium/vi_VN-vais1000-medium.onnx"),
}
N_QUESTIONS = 1        # 진행할 질문 수 (1~2)

OLLAMA = "http://127.0.0.1:11434/api/chat"
NUM_CTX = 8192         # 언어 모델이 한 번에 읽는 길이(토큰)
OUT = Path(__file__).parent.parent / "output"  # 음성 파일을 저장하는 곳
LANG_NAME = {"ko": "Korean", "en": "English", "vi": "Vietnamese"}
