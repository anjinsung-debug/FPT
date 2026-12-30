"""설정. 모델을 바꿀 때는 이 파일만 고친다."""
from pathlib import Path

# ── 언어 모델: 맞춤 질문, 꼬리 질문, 채점 ──
# 사용 중: qwen3.5:4b (3.3GB, Apache 2.0), Ollama로 실행
# 선정 이유 (2026-12-30, i7-1165G7·메모리 16GB 노트북에서 언어마다 예시 답변 1개로 비교)
#                        qwen3.5:4b    qwen2.5:7b
#   빠진 수치를 되물음      3/3 언어      0/3 언어    <- 가장 큰 이유
#   답변 1개 채점           31.7초        36.1초
#   메모리                  3.4GB         5.4GB
#   7b는 결과가 모호한 답변에도 한국어와 영어에서 모든 항목에 5점을 줬다.
# 아쉬운 점: 한국어 질문이 7b보다 길고 딱딱하다.
# Ollama를 쓰는 이유: 내 컴퓨터에서 실행되어 자기소개서가 밖으로 나가지 않고, 모델을 바꾸기 쉽다.
# 바꾸려면 먼저 받는다: ollama pull <모델 이름>
LLM = "qwen3.5:4b"

# ── STT: 음성을 글로 ──
# 사용 중: faster-whisper (MIT). 한국어·영어는 small (0.5GB), 베트남어는 medium (1.5GB)
# 선정 이유: 세 언어를 모두 지원하고 그래픽카드 없이 돌아간다.
#   단어 오류율 (Whisper 논문, FLEURS)   small    medium
#     한국어                             19.6%    16.4%
#     영어                                6.1%     4.4%
#     베트남어                           21.2%    12.7%   <- 차이가 커서 medium
#   large는 이 노트북에서 너무 느릴 것으로 보여 제외했다 (1분 음성에 2~3분 예상, 재보지 않음).
# 주의: 영어 cache를 catch로 받아 적은 적이 있다. 채점 전에 학생이 글을 확인해야 한다.
STT = {"ko": "small", "en": "small", "vi": "medium"}

# ── TTS: 글을 음성으로 ──  (프로그램, 음성)
# 사용 중: 한국어·영어는 Supertonic 3 (모델 OpenRAIL-M), 베트남어는 Piper vais1000 (프로그램 GPL-3.0, 음성 CC BY 4.0)
# 선정 이유
#   Supertonic 3: 제작사 측정 오류율이 한국어 3.26%(글자), 영어 2.06%(단어)로 비교 모델 중 좋은 편이다.
#                 Piper 한국어 음성은 비상업용 데이터로 만들어져 피했다.
#   Piper: Supertonic 3의 베트남어 오류율(4.49%)이 비교 모델 중 나쁜 편이라 베트남어만 따로 쓴다.
#          Piper 자체의 오류율 자료는 찾지 못했다.
# 주의: 자연스러운지는 아직 사람이 들어보고 비교하지 않았다. vais1000은 출처를 표시해야 한다.
TTS = {
    "ko": ("supertonic", "F1"),
    "en": ("supertonic", "F1"),
    "vi": ("piper", "vi/vi_VN/vais1000/medium/vi_VN-vais1000-medium.onnx"),
}

OLLAMA = "http://127.0.0.1:11434/api/chat"
NUM_CTX = 8192     # 언어 모델이 한 번에 읽는 길이(토큰)

# ── 서버 (server.py) ──
PORT = 8000
MAX_LETTER = 5000  # 자기소개서 최대 글자 수 (임시값)
MAX_ANSWER = 5000  # 답변 최대 글자 수 (임시값)
MAX_UPLOAD = 25 * 1024 * 1024  # 요청 하나의 최대 크기. 녹음이 가장 크다
IDLE_MINUTES = 60  # 이 시간 동안 요청이 없으면 면접 내용을 지운다 (임시값)

# ── 터미널에서 모델을 비교할 때 (main.py) ──
LANG = "ko"        # 면접 언어: ko, en, vi
N_QUESTIONS = 1    # 진행할 질문 수 (1~2)
OUT = Path(__file__).parent.parent / "output"  # 음성 파일을 저장하는 곳
