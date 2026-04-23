from app.agents.context_agent import context_agent
from app.agents.support_agent import support_agent
from app.agents.sales_agent import sales_agent
from app.agents.memory_agent import memory_agent
from app.agents.supervisor_agent import supervisor_agent

AGENT_MAP = {
    "context": context_agent,
    "support": support_agent,
    "sales": sales_agent,
    "memory": memory_agent,
    "supervisor": supervisor_agent
}

def dispatch(state, agent_names):
    state = AGENT_MAP["context"](state)

    for name in agent_names:
        state = AGENT_MAP[name](state)

    state = AGENT_MAP["memory"](state)
    state = AGENT_MAP["supervisor"](state)

    return state