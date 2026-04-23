from app.router import route
from app.orchestrator.state_manager import init_state
from app.orchestrator.dispatcher import dispatch
from app.schemas.output_schema import Output

STATE_STORE = {}

def run_engine(input):
    user_id = input.user_id

    if user_id in STATE_STORE:
        state = STATE_STORE[user_id]
        state["message"] = input.message
    else:
        state = init_state(input)

    # 🔥 IMPORTANT: handle active workflow FIRST
    if state.get("active_intent") == "refund":
        state = dispatch(state, ["support"])
        STATE_STORE[user_id] = state

        return Output(
            response=state["response"],
            metadata={"agents": ["support", "workflow_bypass"]}
        )

    # normal routing
    agents = route(state)
    print("ROUTED AGENTS:", agents)

    state = dispatch(state, agents)

    STATE_STORE[user_id] = state

    return Output(response=state["response"], metadata={"agents": agents})