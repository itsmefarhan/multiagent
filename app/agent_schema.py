from typing import TypedDict, Dict, Any

class AgentState(TypedDict):
    user_id: str
    message: str
    context: Dict[str, Any]
    history: list
    products: list
    response: str
