import os
import time
import requests

HF_API_URL = "https://router.huggingface.co/models/google/gemma-2b-it"
HF_API_TOKEN = os.getenv("HF_API_TOKEN")

if not HF_API_TOKEN:
    raise RuntimeError(
        "HF_API_TOKEN is not set. "
        "Please configure it as an environment variable."
    )

HEADERS = {
    "Authorization": f"Bearer {HF_API_TOKEN}",
    "Accept": "application/json",
    "Content-Type": "application/json",
}

def call_llm(prompt: str) -> str:
    return (
        "⚠️ LLM inference is disabled in this public version.\n\n"
        "This project demonstrates a complete RAG pipeline "
        "including document ingestion, chunking, embeddings, "
        "retrieval, and prompt construction.\n\n"
        "The LLM layer can be easily connected to OpenAI, "
        "Hugging Face, or local models."
    )


    payload = {
        "inputs": prompt,
        "parameters": {
            "max_new_tokens": 300,
            "temperature": 0.2,
            "return_full_text": False
        }
    }

    for attempt in range(3):
        response = requests.post(
            HF_API_URL,
            headers=HEADERS,
            json=payload,
            timeout=60
        )

        if response.status_code == 200:
            result = response.json()
            if isinstance(result, list) and result:
                return result[0].get("generated_text", "").strip()
            return "Unexpected model response."

        # Cold start / queue
        if response.status_code in (503, 504) and attempt < 2:
            time.sleep(5)
            continue

        raise RuntimeError(
            f"Hugging Face API error {response.status_code}: {response.text}"
        )

    return "Model temporarily unavailable."
