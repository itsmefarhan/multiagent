from app.services.llm_service import call_llm_json
import json
import re

def router_agent(state):
    prompt = f"""
You are a strict routing system.

Return ONLY a JSON array like:
["sales"] or ["support"]

User message: {state['message']}
"""

    res = call_llm_json(prompt)

    print("RAW ROUTER OUTPUT:", repr(res))

    if not res:
        return ["support"]

    # 🔥 REMOVE <think> blocks first
    res = re.sub(r"<think>.*?</think>", "", res, flags=re.DOTALL).strip()

    # 🔥 extract JSON safely
    match = re.search(r"\[.*\]", res)

    if not match:
        return ["support"]

    try:
        return json.loads(match.group())
    except Exception:
        return ["support"]