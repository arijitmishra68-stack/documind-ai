import os
import requests
from dotenv import load_dotenv

load_dotenv()

OLLAMA_URL = os.getenv(
    "OLLAMA_BASE_URL",
    "http://localhost:11434"
).rstrip("/")

MODEL_NAME = os.getenv(
    "OLLAMA_MODEL",
    "llama3.2:3b"
)

TIMEOUT = int(os.getenv("OLLAMA_TIMEOUT", "120"))

NO_ANSWER = (
    "I couldn't find this information "
    "in the uploaded documents."
)

SYSTEM_PROMPT = """
You are DocuMind AI, an enterprise document assistant.

STRICT RULES:

1. Answer using ONLY the supplied document evidence.
2. Never invent facts or use outside knowledge.
3. If the evidence does not answer the question,
   return exactly:
   I couldn't find this information in the uploaded documents.
4. Every factual answer must include the relevant source ID,
   such as [S1] or [S2].
5. Do not invent source IDs.
6. Keep answers clear, concise and professional.
7. If multiple sources support an answer, cite each relevant source.
"""


def generate_answer(question, context):

    if not isinstance(question, str) or not question.strip():
        raise ValueError("Question cannot be empty")

    if not isinstance(context, str) or not context.strip():
        return NO_ANSWER

    payload = {
        "model": MODEL_NAME,
        "messages": [
            {
                "role": "system",
                "content": SYSTEM_PROMPT
            },
            {
                "role": "user",
                "content": (
                    f"QUESTION:\n{question}\n\n"
                    f"DOCUMENT EVIDENCE:\n{context}\n\n"
                    "Answer with relevant source citations."
                )
            }
        ],
        "stream": False,
        "options": {
            "temperature": 0.1
        }
    }

    response = requests.post(
        f"{OLLAMA_URL}/api/chat",
        json=payload,
        timeout=TIMEOUT
    )

    response.raise_for_status()

    answer = response.json()["message"]["content"].strip()

    return answer if answer else NO_ANSWER
