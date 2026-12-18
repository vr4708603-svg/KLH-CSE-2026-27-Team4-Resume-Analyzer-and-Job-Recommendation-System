import requests
import time

OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL = "llama3.2"


def call_ollama(prompt):
    start_time = time.time()

    payload = {
        "model": MODEL,
        "prompt": prompt,
        "stream": False
    }

    response = requests.post(OLLAMA_URL, json=payload)
    response.raise_for_status()

    result = response.json()

    latency = time.time() - start_time

    return {
        "response": result["response"],
        "latency": latency,
        "input_tokens": result.get("prompt_eval_count", 0),
        "output_tokens": result.get("eval_count", 0)
    }