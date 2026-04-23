from app.services.memory_service import save_memory

def memory_agent(state):
    save_memory(state["user_id"], {"msg": state["message"], "res": state["response"]})
    return state
