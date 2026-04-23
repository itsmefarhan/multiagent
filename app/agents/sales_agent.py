from app.services.llm_service import call_llm

def sales_agent(state):
    prompt = f"""
You are a sales assistant.

You MUST only use the product list provided below.
Do NOT invent new products.
Do NOT generalize categories.
If a product is not in the list, say it is not available.

AVAILABLE PRODUCTS (STRICT SOURCE OF TRUTH):
{state['products']}

RULES:
- Only use items from the list above
- If user asks for products → list only those
- If no match → say "No matching products found"
- Be concise
- No reasoning or explanation

User query: {state['message']}
"""

    state["response"] = call_llm(prompt)
    print("PRODUCTS STATE:", state["products"])
    return state