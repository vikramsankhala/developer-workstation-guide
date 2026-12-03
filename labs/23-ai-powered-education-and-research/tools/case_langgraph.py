from typing import TypedDict
from langgraph.graph import StateGraph, START, END
from langgraph.checkpoint.memory import InMemorySaver
from langgraph.types import interrupt, Command
class S(TypedDict):
    note: str
def gate(s): return {"note": interrupt("approve?") + ": " + s["note"]}
g=StateGraph(S); g.add_node("gate",gate); g.add_edge(START,"gate"); g.add_edge("gate",END)
app=g.compile(checkpointer=InMemorySaver()); c={"configurable":{"thread_id":"1"}}
app.invoke({"note":"Revise ratio"},c)
print(app.invoke(Command(resume="approved"),c)["note"])
