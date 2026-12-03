from pydantic import BaseModel, ValidationError, Field
class Item(BaseModel):
    question: str
    answer: str
    source: str = Field(min_length=3)
try: Item(question="2/4?",answer="0.5",source="")
except ValidationError: print("rejected: no source")
