from pydantic import BaseModel, Field
from pydantic_ai import Agent
from pydantic_ai.models.test import TestModel
class Reply(BaseModel):
    answer: str
    source: str
    confidence: float = Field(ge=0, le=1)
agent = Agent(TestModel(), output_type=Reply)
print(type(agent.run_sync("Fee?").output).__name__)
