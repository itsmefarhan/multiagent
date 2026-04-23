from app.services.llm_service import call_llm
from app.services.product_service import fetch_products

def support_agent(state):

    products = fetch_products()
    user_msg = state["message"].lower()

    # ---------------------------
    # STEP 1: INITIATE REFUND
    # ---------------------------
    if "refund" in user_msg or "return" in user_msg:

        product_name = None

        for p in products:
            if p["name"].lower() in user_msg:
                product_name = p["name"]
                break

        if product_name:
            state["active_intent"] = "refund"
            state["pending_product"] = product_name

            state["response"] = (
                f"Got it. You want to return {product_name}. "
                "Please confirm by replying 'yes'."
            )
            return state

        state["response"] = "Product not found. Cannot process refund."
        return state

    # ---------------------------
    # STEP 2: CONFIRMATION STEP
    # ---------------------------
    if state.get("active_intent") == "refund" and user_msg.strip() == "yes":

        product = state.get("pending_product")

        if product:
            state["response"] = f"Refund successfully initiated for {product}."
        else:
            state["response"] = "No pending refund found."

        # reset state after completion
        state["active_intent"] = None
        state["pending_product"] = None

        return state

    # ---------------------------
    # FALLBACK SUPPORT CHAT
    # ---------------------------
    prompt = f"""
You are a support agent.

User issue: {state['message']}
"""

    state["response"] = call_llm(prompt)
    return state