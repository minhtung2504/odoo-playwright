"""Minimal Ollama chat client (standard library only)."""
from __future__ import annotations

import json
import os
import re
import urllib.error
import urllib.request
from dataclasses import dataclass, field

DEFAULT_HOST = "http://localhost:11434"
DEFAULT_MODEL = "gemma4:12b"


class OllamaError(RuntimeError):
    pass


@dataclass
class OllamaClient:
    model: str = field(default_factory=lambda: os.environ.get("OLLAMA_MODEL", DEFAULT_MODEL))
    host: str = field(default_factory=lambda: os.environ.get("OLLAMA_HOST", DEFAULT_HOST))
    num_ctx: int = 32768
    temperature: float = 0.2
    timeout: int = 900
    num_predict: int = 8192  # caps a runaway answer
    think: bool = False  # thinking models (gemma4, qwen3...) otherwise spend minutes reasoning

    def _post(self, path: str, payload: dict) -> dict:
        host = self.host if self.host.startswith("http") else "http://" + self.host
        request = urllib.request.Request(
            host.rstrip("/") + path, data=json.dumps(payload).encode("utf-8"),
            headers={"Content-Type": "application/json"}, method="POST")
        try:
            with urllib.request.urlopen(request, timeout=self.timeout) as response:
                return json.loads(response.read().decode("utf-8"))
        except urllib.error.HTTPError as exc:
            detail = exc.read().decode("utf-8", "replace")[:500]
            raise OllamaError(f"Ollama trả lỗi {exc.code}: {detail}") from exc
        except urllib.error.URLError as exc:
            raise OllamaError(f"Không kết nối được Ollama ở {host} ({exc.reason}). "
                              "Đã chạy 'ollama serve' chưa?") from exc

    def models(self) -> list[str]:
        host = self.host if self.host.startswith("http") else "http://" + self.host
        try:
            with urllib.request.urlopen(host.rstrip("/") + "/api/tags", timeout=10) as response:
                return [m["name"] for m in json.loads(response.read()).get("models", [])]
        except (urllib.error.URLError, OSError) as exc:
            raise OllamaError(f"Không kết nối được Ollama ở {host}: {exc}") from exc

    def chat(self, system: str, user: str, *, json_mode: bool = False) -> str:
        payload = {
            "model": self.model, "stream": False,
            "messages": [{"role": "system", "content": system}, {"role": "user", "content": user}],
            "options": {"temperature": self.temperature, "num_ctx": self.num_ctx},
        }
        payload["options"]["num_predict"] = self.num_predict
        if json_mode:
            payload["format"] = "json"
        payload["think"] = self.think
        try:
            data = self._post("/api/chat", payload)
        except OllamaError as exc:
            if "think" not in str(exc).lower():
                raise
            payload.pop("think")  # model without a thinking switch
            data = self._post("/api/chat", payload)
        content = (data.get("message") or {}).get("content", "")
        if not content.strip():
            raise OllamaError("Model trả về nội dung rỗng")
        return content


FENCE = re.compile(r"```(?:python|py)?[ \t]*\n(.*?)```", re.DOTALL)


def extract_code(reply: str) -> str:
    """The Python the model wrote: the longest fenced block, else the reply itself."""
    reply = re.sub(r"<think>.*?</think>", "", reply, flags=re.DOTALL)
    blocks = FENCE.findall(reply)
    if blocks:
        return max(blocks, key=len).strip()
    unclosed = re.search(r"```(?:python|py)?[ \t]*\n(.*)$", reply, re.DOTALL)
    return (unclosed.group(1) if unclosed else reply).strip()


def extract_json(reply: str) -> dict:
    reply = re.sub(r"<think>.*?</think>", "", reply, flags=re.DOTALL).strip()
    fenced = re.search(r"```(?:json)?\s*\n(.*?)```", reply, re.DOTALL)
    if fenced:
        reply = fenced.group(1)
    start, end = reply.find("{"), reply.rfind("}")
    if start < 0 or end < start:
        raise OllamaError("Model không trả về JSON")
    try:
        value = json.loads(reply[start:end + 1])
    except json.JSONDecodeError as exc:
        raise OllamaError(f"JSON của model bị lỗi: {exc}") from exc
    if not isinstance(value, dict):
        raise OllamaError("JSON của model phải là một object")
    return value
