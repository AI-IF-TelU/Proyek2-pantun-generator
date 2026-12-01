"""Klien kecil untuk REST API Ollama (tanpa library tambahan selain requests)."""

from __future__ import annotations

import os

import requests

from pantun.paths import load_config


def _host() -> str:
    return os.environ.get("OLLAMA_HOST") or load_config("eval")["ollama"]["host"]


def chat(
    model: str,
    messages: list[dict],
    *,
    temperature: float = 0.8,
    top_p: float = 0.9,
    num_predict: int = 120,
    seed: int | None = None,
    timeout: int = 120,
) -> str:
    """Kirim percakapan ke Ollama, kembalikan teks jawaban."""
    opsi = {"temperature": temperature, "top_p": top_p, "num_predict": num_predict}
    if seed is not None:
        opsi["seed"] = seed
    r = requests.post(
        f"{_host().rstrip('/')}/api/chat",
        json={"model": model, "messages": messages, "stream": False, "options": opsi},
        timeout=timeout,
    )
    r.raise_for_status()
    return r.json()["message"]["content"]


def model_tersedia() -> list[str]:
    r = requests.get(f"{_host().rstrip('/')}/api/tags", timeout=10)
    r.raise_for_status()
    return [m["name"] for m in r.json().get("models", [])]
