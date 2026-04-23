from app.orchestrator.engine import run_engine
from app.schemas.input_schema import UserInput


def test_flow():
    res = run_engine(UserInput(user_id="1", message="I want to buy a phone"))
    assert res.response
