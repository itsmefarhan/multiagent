def supervisor_agent(state):
    if not state.get("response") or len(state["response"].strip()) == 0:
        state["response"] = "Fallback response"
    return state
