from app.agents.router_agent import router_agent

def test_router():
    state = {"message": "I want to buy this"}
    assert isinstance(router_agent(state), list)
