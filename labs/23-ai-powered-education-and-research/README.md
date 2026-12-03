# Laboratory 23: AI-powered education and research

Combine a knowledge graph, retrieval and agents, and keep a teacher in charge of anything that affects a learner.

**Time:** about 7 hours  
**Environment:** Labs\EducationAI\.venv

## The case

The studio wants a tutor that knows which concept a learner is missing, explains with a cited source and never marks anyone down on its own authority.

## You will be able to

- Represent a curriculum as a graph
- Retrieve evidence for explanations
- Orchestrate steps with a human gate
- Evaluate a tutor against learner-safe criteria

## Worked laboratory

File: [`concept_gap.py`](concept_gap.py)

Output from the Linux test run:

```text
missing before interest: ['ratio', 'percentage']
teach next: ratio
```

Ratio and percentage are missing, and ratio is taught next.

**Prompt for an AI coding assistant**

```text
Add a lesson file per concept and make concept_gap.py return the explanation with its file name. If a lesson is missing, queue it for a teacher instead of generating one.
```

**Verify:** Marking ratio as mastered must change the next concept to percentage.

## Costs

### Free

- LangGraph, Pydantic AI, rdflib, FastAPI, Streamlit, LlamaIndex, Google ADK, Semantic Kernel, DSPy, Haystack, CrewAI, MCP SDK, Gradio, Owlready2, AutoGen (maintenance mode), Ollama local, llama.cpp, FAISS, Chroma, Qdrant open source, PostgreSQL with pgvector, Neo4j Community, Apache Jena, Protege

### Free tier or free with conditions

- Qdrant Cloud free single node (1 GB RAM, 4 GB disk)
- Neo4j AuraDB Free (one database)
- Ollama cloud starter usage
- Hugging Face static Spaces and limited free ZeroGPU Spaces

### Paid options

- Ollama Pro USD 20 a month
- Hugging Face PRO USD 9 a month
- Neo4j AuraDB Professional from USD 65 per GB a month
- Paid vector database and model APIs

## Software tutorials

### Free

#### langgraph

*Lite · Python wheel*

**Case.** Pause the tutor until a teacher approves feedback.

File: [`tools/case_langgraph.py`](tools/case_langgraph.py)

```python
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
```

Output from the Linux test run:

```text
approved: Revise ratio
```

**Check.** Nothing is released until resume supplies the approval.

#### pydantic-ai

*Lite · Python wheel*

**Case.** Quiz items must always carry a source.

File: [`tools/case_pydantic-ai.py`](tools/case_pydantic-ai.py)

```python
from pydantic import BaseModel, ValidationError, Field
class Item(BaseModel):
    question: str
    answer: str
    source: str = Field(min_length=3)
try: Item(question="2/4?",answer="0.5",source="")
except ValidationError: print("rejected: no source")
```

Output from the Linux test run:

```text
rejected: no source
```

**Check.** An unsourced item cannot be created.

#### rdflib

*Lite · Python wheel*

**Case.** Export the curriculum for a partner.

File: [`tools/case_rdflib.py`](tools/case_rdflib.py)

```python
from rdflib import Graph, URIRef
g=Graph(); g.add((URIRef("urn:mgs:ratio"),URIRef("urn:mgs:neededFor"),URIRef("urn:mgs:percentage")))
t=g.serialize(format="turtle"); print(len(Graph().parse(data=t,format="turtle")))
```

Output from the Linux test run:

```text
1
```

**Check.** One triple survives the round trip.

#### fastapi

*Lite · Python wheel*

**Case.** Serve the next-concept decision to the portal.

File: [`tools/case_fastapi.py`](tools/case_fastapi.py)

```python
from fastapi import FastAPI
from fastapi.testclient import TestClient
app=FastAPI()
@app.get("/next")
def nxt(mastered: str=""):
    order=["fractions","ratio","percentage"]; done=set(mastered.split(","))
    return {"next": next((c for c in order if c not in done),"interest")}
print(TestClient(app).get("/next?mastered=fractions").json())
```

Output from the Linux test run:

```text
{'next': 'ratio'}
```

**Check.** Returns ratio.

#### streamlit

*Lite · Python wheel*

**Case.** A teacher approval screen.

Steps, not run:

1. List pending explanations in a table.
2. Add Approve and Return buttons that write to a log with the teacher's name.
3. Run on the local network only.

**Check.** Every released item has an approver in the log.

#### llama-index

*Full · Python wheel*

**Case.** Retrieve the lesson paragraph with its source.

Steps, not run:

1. Load lesson files with SimpleDirectoryReader.
2. Configure a local embedding model.
3. Query and print source file names with the text.

**Check.** Each answer shows a file the teacher can open.

#### google-adk

*Full · Python wheel*

**Case.** A study-planner agent with one tool.

Steps, not run:

1. Wrap the next-concept function as a tool.
2. Define the agent with instructions to refuse grading.
3. Test adversarial requests in adk web.

**Check.** Requests to change marks are refused and logged.

#### semantic-kernel

*Full · Python wheel*

**Case.** A partner already runs a .NET and Python plugin set.

Steps, not run:

1. Register the next-concept function as a plugin.
2. Invoke it through the kernel.
3. Record a migration note toward Microsoft Agent Framework.

**Check.** The function works and the migration risk is written down.

**Cost and limits.** In maintenance mode.

#### dspy

*Full · Python wheel*

**Case.** Improve the explanation prompt against examples instead of by taste.

Steps, not run:

1. Define a signature with concept in and explanation out.
2. Write 20 examples and a metric requiring the source term.
3. Compile and compare on held-out examples.

**Check.** Held-out score is reported before and after.

**Cost and limits.** Needs a model backend.

#### haystack-ai

*Full · Python wheel*

**Case.** A transparent retrieval pipeline.

File: [`tools/case_haystack-ai.py`](tools/case_haystack-ai.py)

```python
from haystack import Document
from haystack.document_stores.in_memory import InMemoryDocumentStore
from haystack.components.retrievers.in_memory import InMemoryBM25Retriever
s=InMemoryDocumentStore(); s.write_documents([Document(content="A ratio compares two quantities."),Document(content="Interest is the cost of borrowing.")])
print(InMemoryBM25Retriever(s,top_k=1).run("what is a ratio")["documents"][0].content)
```

Output from the Linux test run:

```text
A ratio compares two quantities.
```

**Check.** The ratio sentence is retrieved.

#### crewai

*Full · Python wheel*

**Case.** Draft and review a lesson with two roles.

Steps, not run:

1. Define a writer and a checker agent with narrow tasks.
2. Require the checker to list unsupported claims.
3. Cap iterations and cost.

**Check.** A teacher still signs off the lesson.

**Cost and limits.** The framework is open source; hosted platform and models may cost money.

#### mcp

*Full · Python wheel*

**Case.** Expose the curriculum graph to any compatible assistant.

File: [`tools/case_mcp.py`](tools/case_mcp.py)

```python
import asyncio
from mcp.server.mcpserver import MCPServer   # mcp 2.x
s=MCPServer("curriculum")
@s.tool()
def prerequisites(concept: str) -> list[str]:
    """List prerequisites."""
    return {"percentage":["ratio"]}.get(concept,[])
print(asyncio.run(s.list_tools())[0].name, prerequisites("percentage"))
```

Output from the Linux test run:

```text
prerequisites ['ratio']
```

**Check.** The tool is listed and returns ratio.

**Cost and limits.** mcp 2.x renamed FastMCP to MCPServer.

#### owlready2

*Full · Python wheel*

**Case.** Define concept classes formally.

File: [`tools/case_owlready2.py`](tools/case_owlready2.py)

```python
from owlready2 import get_ontology, Thing
o=get_ontology("urn:mgs:onto#")
with o:
    class Concept(Thing): pass
    class neededFor(Concept >> Concept): pass
r=Concept("ratio"); p=Concept("percentage"); r.neededFor=[p]
print([c.name for c in r.neededFor])
```

Output from the Linux test run:

```text
['percentage']
```

**Check.** percentage.

#### AutoGen

*Manual / server / web*

**Case.** An older multi-agent script must be understood before replacement.

Steps, not run:

1. Run it in an isolated environment with a spending cap.
2. Document agents, tools and stop condition.
3. Plan the port to Microsoft Agent Framework.

**Check.** The port plan has an equivalence test.

**Cost and limits.** In maintenance mode; use for existing code only.

#### llama.cpp

*Manual / server / web*

**Case.** A smaller footprint on an old laptop.

PowerShell, not run:

```powershell
llama-cli -m .\models\tutor.gguf -p "Explain a ratio." -n 80
```

**Check.** Tokens per second and memory use are recorded.

#### FAISS

*Manual / server / web*

**Case.** Fast nearest-neighbour search over lesson vectors.

Steps, not run:

1. Install the CPU package in this lab.
2. Build IndexFlatIP on normalised vectors.
3. Compare its top results with a NumPy brute force.

**Check.** Both return the same neighbours.

#### Chroma

*Manual / server / web*

**Case.** A persistent local vector store for a pilot.

Steps, not run:

1. Create a PersistentClient with a project folder.
2. Add lesson chunks with file metadata.
3. Query with a metadata filter.

**Check.** Data remain after restart.

#### PostgreSQL / pgvector

*Manual / server / web*

**Case.** Keep records and vectors in one database.

Steps, not run:

1. Enable CREATE EXTENSION vector.
2. Create a table with a vector column and course id.
3. Order by distance with a WHERE on course.

**Check.** Row-level permissions apply to vector queries too.

#### Apache Jena

*Manual / server / web*

**Case.** Serve the RDF curriculum over SPARQL.

Steps, not run:

1. Install Java and start Fuseki.
2. Load the Turtle file into a dataset.
3. Run the prerequisite query.

**Check.** Same concepts as in Python.

#### Protégé

*Manual / server / web*

**Case.** A teacher edits the ontology without code.

Steps, not run:

1. Open the OWL file.
2. Add a concept and relation.
3. Run a reasoner for consistency.

**Check.** Reasoner reports no inconsistency.

### Free tier

#### gradio

*Full · Python wheel*

**Case.** A quick demo for teachers.

Steps, not run:

1. Wrap the next-concept function in gr.Interface.
2. Launch locally without a public share link.
3. Collect five teachers' comments.

**Check.** No learner data is entered in the demo.

**Cost and limits.** The library is free; hosting a Gradio Space may need a paid plan.

#### Ollama

*Manual / server / web*

**Case.** Run the tutor without sending data out.

PowerShell, not run:

```powershell
ollama pull $env:TUTOR_MODEL
ollama run $env:TUTOR_MODEL "Explain a ratio in two sentences."
```

**Check.** It answers with the network disconnected after download.

**Cost and limits.** Local use is free; cloud usage has a free starter level and paid plans. Model licences differ.

#### Qdrant

*Manual / server / web*

**Case.** Vector search with filtering per course.

Steps, not run:

1. Run the open-source server in a container or use the free cloud node.
2. Create a collection and upsert with a course payload.
3. Search with a course filter.

**Check.** No result crosses courses.

**Cost and limits.** Self-host is free; the cloud free node is small; larger clusters are paid.

#### Neo4j

*Manual / server / web*

**Case.** Browse the prerequisite graph visually.

Steps, not run:

1. Use Community edition locally or AuraDB Free.
2. Create Concept nodes and NEEDED_FOR relationships.
3. Query a variable-length path to interest.

**Check.** The path matches the rdflib result.

**Cost and limits.** Free options exist with limits; larger managed service is paid.

## Pitfalls

- A tutor that sounds sure teaches errors confidently
- Learner data needs consent and deletion
- Start new Microsoft agent work on Agent Framework rather than AutoGen or Semantic Kernel

## Checkpoint

1. Why a graph and not only a chatbot?
2. What stays with the teacher?
3. Why evaluate on unanswerable questions?

<details><summary>Answers</summary>

1. It makes prerequisites explicit and checkable.
2. Grades and anything consequential.
3. To measure honest refusal.

</details>
