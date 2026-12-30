"""언어 모델 (Ollama)."""
import json
import urllib.error
import urllib.request

import config


class LLMError(Exception):
    """답을 받았지만 쓸 수 없다. 다시 시도하면 될 수도 있다."""


class LLMDown(LLMError):
    """Ollama가 꺼져 있거나 모델이 없다."""


def ask(prompt, schema, retry=False):
    """언어 모델에 묻고 schema 형식의 dict를 받는다. retry면 다른 답이 나오게 한다."""
    body = {
        "model": config.LLM,
        "messages": [{"role": "user", "content": prompt}],
        "format": schema,
        "stream": False,
        "think": False,
        # 긴 글이 조용히 잘리지 않고 오류가 나게 한다
        "truncate": False,
        "shift": False,
        "keep_alive": "1h",
        "options": {"num_ctx": config.NUM_CTX, "num_predict": 1024,
                    "temperature": 0.7 if retry else 0, "seed": 2 if retry else 1},
    }
    request = urllib.request.Request(
        config.OLLAMA, json.dumps(body).encode(), {"Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(request, timeout=900) as response:
            data = json.load(response)
    except urllib.error.HTTPError as e:
        message = e.read().decode(errors="replace")
        if e.code == 404:
            raise LLMDown(f"모델이 없습니다. 먼저 받으세요: ollama pull {config.LLM}") from e
        raise LLMError(f"Ollama 오류: {message}") from e
    except OSError as e:
        raise LLMDown("Ollama에 연결할 수 없습니다. Ollama를 먼저 실행하세요.") from e
    if data.get("eval_duration"):
        speed = data["eval_count"] / (data["eval_duration"] / 1e9)
        print(f"  ({data.get('prompt_eval_count', 0)}토큰 읽음, {data['eval_count']}토큰 씀, 초당 {speed:.1f}토큰)")
    if data.get("done_reason") == "length":
        raise LLMError("답변이 너무 길어 중간에 끊겼습니다.")
    try:
        return json.loads(data["message"]["content"])
    except ValueError as e:
        raise LLMError("답변 형식이 잘못되었습니다.") from e
