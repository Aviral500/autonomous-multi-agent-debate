import subprocess
import os

MODEL_NAME = "gemma:2b"

def run_llm(prompt: str) -> str:
    try:
        result = subprocess.run(
            [
                "ollama", "run", MODEL_NAME,
                "--keepalive", "5m"
            ],
            input=prompt.encode("utf-8"),
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            env={**os.environ, "PYTHONIOENCODING": "utf-8"},
            check=True
        )

        return result.stdout.decode("utf-8", errors="replace").strip()

    except subprocess.CalledProcessError as e:
        err = e.stderr.decode("utf-8", errors="replace") if e.stderr else "Unknown error"
        return f"[LLM ERROR]: {err}"
