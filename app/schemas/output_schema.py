from pydantic import BaseModel

class Output(BaseModel):
    response: str
    metadata: dict = {}
