def init_state(input):
    return {
        "user_id": input.user_id,
        "message": input.message,
        "active_intent": None,
        "pending_product": None,
        "products": [],
        "response": ""
    }