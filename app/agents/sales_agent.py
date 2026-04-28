from app.services.llm_service import call_llm
from app.services.product_service import fetch_products

def sales_agent(state):

    products = fetch_products()
    user_msg = state["message"].lower()

    # ---------------------------
    # STEP 1: PURCHASE INTENT
    # ---------------------------
    if "buy" in user_msg or "purchase" in user_msg:

        product_name = None

        for p in products:
            if p["name"].lower() in user_msg:
                product_name = p["name"]
                break

        if product_name:
            state["active_intent"] = "purchase"
            state["pending_product"] = product_name

            state["response"] = (
                f"{product_name} is available. "
                "Do you want to proceed with the purchase? (yes/no)"
            )
            return state

        state["response"] = "Product not found."
        return state

    # ---------------------------
    # STEP 2: CONFIRM PURCHASE
    # ---------------------------
    if state.get("active_intent") == "purchase" and user_msg.strip() == "yes":

        product = state.get("pending_product")

        state["response"] = f"Purchase confirmed for {product}. Order placed successfully."

        # reset state
        state["active_intent"] = None
        state["pending_product"] = None

        return state

    # ---------------------------
    # STEP 3: LIST PRODUCTS
    # ---------------------------
    if "product" in user_msg or "available" in user_msg:

        product_list = "\n".join([p["name"] for p in products])

        state["response"] = f"Here are our available products:\n\n{product_list}"
        return state

    # ---------------------------
    # FALLBACK (LLM)
    # ---------------------------
    prompt = f"""
You are a sales assistant.

User query: {state['message']}
Available products: {products}
"""

    state["response"] = call_llm(prompt)
    return state
# from app.services.llm_service import call_llm

# def sales_agent(state):
#     prompt = f"""
# You are a sales assistant.

# You MUST only use the product list provided below.
# Do NOT invent new products.
# Do NOT generalize categories.
# If a product is not in the list, say it is not available.

# AVAILABLE PRODUCTS (STRICT SOURCE OF TRUTH):
# {state['products']}

# RULES:
# - Only use items from the list above
# - If user asks for products → list only those
# - If no match → say "No matching products found"
# - Be concise
# - No reasoning or explanation

# User query: {state['message']}
# """

#     state["response"] = call_llm(prompt)
#     print("PRODUCTS STATE:", state["products"])
#     return state
