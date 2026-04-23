from app.services.memory_service import get_memory
from app.services.product_service import fetch_products

def context_agent(state):
    state["history"] = get_memory(state["user_id"])
    state["products"] = fetch_products()
    state["context"] = {
        "last_interaction": state["history"][-1] if state["history"] else None
    }
    return state
