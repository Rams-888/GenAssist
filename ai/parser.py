import json
import ollama

from constants import AI_MODEL
from ai.prompts import SYSTEM_PROMPT


def parse_command(command):

    response = ollama.chat(
        model=AI_MODEL,
        messages=[
            {
                "role": "system",
                "content": SYSTEM_PROMPT
            },
            {
                "role": "user",
                "content": command
            }
        ]
    )

    content = response["message"]["content"].strip()

    # Remove markdown if LLM returns ```json ... ```
    if content.startswith("```"):
        content = content.replace("```json", "")
        content = content.replace("```", "")
        content = content.strip()

    try:
        data = json.loads(content)

    except Exception:

        data = {
            "intent": "UNKNOWN",
            "parameters": {}
        }

    if "parameters" not in data:
        data["parameters"] = {}

    return data