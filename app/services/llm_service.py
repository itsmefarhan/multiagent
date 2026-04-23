import os
import re
from groq import Groq
from dotenv import load_dotenv

load_dotenv()

def get_client():
    return Groq(api_key=os.getenv("GROQ_API_KEY"))


# 🔥 HARD CLEANER (important fix)
def clean_output(text: str) -> str:
    if not text:
        return ""

    text = text.strip()

    # 1. Remove <think> blocks completely
    text = re.sub(r"<think>.*?</think>", "", text, flags=re.DOTALL)

    # 2. Remove common reasoning prefixes (extra safety)
    bad_starts = ["Okay,", "Alright,", "I need to", "Let me", "First,"]
    for b in bad_starts:
        if text.startswith(b):
            lines = text.split("\n")
            text = lines[-1].strip()

    return text.strip()


def call_llm(prompt: str) -> str:
    client = get_client()

    completion = client.chat.completions.create(
        model="qwen/qwen3-32b",
        messages=[
            {
                "role": "system",
                "content": (
                    "You are a helpful assistant. "
                    "Do NOT output <think> tags. "
                    "Do NOT show reasoning. "
                    "Only return final user-facing answer."
                )
            },
            {"role": "user", "content": prompt}
        ],
        temperature=0.3
    )

    output = completion.choices[0].message.content
    return clean_output(output)


def call_llm_json(prompt: str) -> str:
    client = get_client()

    completion = client.chat.completions.create(
        model="qwen/qwen3-32b",
        messages=[
            {
                "role": "system",
                "content": (
                    "You are a strict JSON generator. "
                    "Return ONLY valid JSON. No text. No explanations. "
                    "Do not use <think> tags."
                )
            },
            {"role": "user", "content": prompt}
        ],
        temperature=0
    )

    output = completion.choices[0].message.content
    return clean_output(output)