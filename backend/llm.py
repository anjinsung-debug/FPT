"""언어 모델 (Ollama)."""
import json
import sys
import urllib.error
import urllib.request

import config


def ask(prompt, schema):
    """언어 모델에 묻고 schema 형식의 dict를 받는다."""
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
        "options": {"num_ctx": config.NUM_CTX, "temperature": 0, "seed": 1, "num_predict": 1024},
    }
    request = urllib.request.Request(
        config.OLLAMA, json.dumps(body).encode(), {"Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(request, timeout=900) as response:
            data = json.load(response)
    except urllib.error.HTTPError as e:
        sys.exit(f"Ollama 오류: {e.read().decode(errors='replace')}")
    except urllib.error.URLError:
        sys.exit("Ollama에 연결할 수 없습니다. Ollama를 먼저 실행하세요.")
    speed = data["eval_count"] / (data["eval_duration"] / 1e9)
    print(f"  ({data.get('prompt_eval_count', 0)}토큰 읽음, {data['eval_count']}토큰 씀, 초당 {speed:.1f}토큰)")
    if data.get("done_reason") == "length":
        sys.exit("답변이 너무 길어 중간에 끊겼습니다.")
    return json.loads(data["message"]["content"])
