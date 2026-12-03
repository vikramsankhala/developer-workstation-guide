from typing import TypedDict
from langgraph.graph import StateGraph, START, END
class S(TypedDict):
    score: float
    route: str
g = StateGraph(S)
g.add_node("answer", lambda s: {"route":"answered"})
g.add_node("human", lambda s: {"route":"escalated"})
g.add_conditional_edges(START, lambda s: "answer" if s["score"]>0.5 else "human")
g.add_edge("answer", END); g.add_edge("human", END)
app = g.compile()
print(app.invoke({"score":0.9})["route"], app.invoke({"score":0.2})["route"])
