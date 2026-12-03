# Laboratory 02: AI and agentic frameworks

This laboratory turns language models into controlled applications: data in, retrieval, a model call, a typed answer, an evaluation and a human fallback.

**Time:** about 6 hours  
**Environment:** Labs\AI\.venv

## The case

The studio's help desk answers the same 30 admission questions all day. The director wants an assistant that quotes the prospectus, says when it does not know, and hands hard cases to a person.

## You will be able to

- Build a retrieval step you can test without any paid API
- Force model output into a typed schema
- Wire a graph with a human-in-the-loop branch
- Measure answer quality before release

## Worked laboratory

File: [`retrieve_or_escalate.py`](retrieve_or_escalate.py)

Output from the Linux test run:

```text
[source 0] The fee for the data course is 18000 rupees, payable in two instalments.
ESCALATE to a counsellor
```

The fee question returns source 0. The hostel question escalates because no passage supports it.

**Prompt for an AI coding assistant**

```text
Extend retrieve_or_escalate.py with ten labelled questions, five answerable and five not. Report accuracy and list every wrong case. Do not change the threshold until the report exists.
```

**Verify:** At least one deliberately unanswerable question must escalate; a run where nothing escalates is a failed test.

## Costs

### Free

- NumPy, pandas, scikit-learn, FastAPI, Uvicorn, Streamlit, LangGraph, LangChain, MCP SDK, Pydantic AI, ONNX Runtime, pypdf, python-dotenv, LlamaIndex, Google ADK, OpenVINO, Transformers, Sentence Transformers, Ragas, MLflow, PyTorch, Docling, TensorFlow

### Free tier or free with conditions

- Gemini API has a rate-limited free tier for certain models; free-tier content is used to improve Google products

### Paid options

- OpenAI API (treat as paid)
- Anthropic API (paid; a small trial credit for new accounts)
- Gemini API paid tier
- Hosted observability and agent platforms around LangChain and LlamaIndex (check vendor terms)

## Software tutorials

### Free

#### numpy

*Lite · Python wheel*

**Case.** Help-desk embeddings must be ranked by similarity to a new question.

File: [`tools/case_numpy.py`](tools/case_numpy.py)

```python
import numpy as np
docs = np.array([[1,0,0],[0.6,0.8,0],[0,0,1]], float)
q = np.array([0.7,0.7,0])
sim = docs @ q / (np.linalg.norm(docs,axis=1)*np.linalg.norm(q))
print(sim.round(3), "best =", sim.argmax())
```

Output from the Linux test run:

```text
[0.707 0.99  0.   ] best = 1
```

**Check.** Row 1 ranks first.

#### pandas

*Lite · Python wheel*

**Case.** The director wants to know which question topics reach humans most.

File: [`tools/case_pandas.py`](tools/case_pandas.py)

```python
import pandas as pd
t = pd.DataFrame({"topic":["fee","hostel","fee","visa","hostel","hostel"],"escalated":[0,1,0,1,1,1]})
print(t.groupby("topic")["escalated"].mean().sort_values(ascending=False))
```

Output from the Linux test run:

```text
topic
hostel    1.0
visa      1.0
fee       0.0
Name: escalated, dtype: float64
```

**Check.** Hostel and visa escalate every time; they need new source documents.

#### scikit-learn

*Lite · Python wheel*

**Case.** Incoming messages must be routed to admissions or accounts.

File: [`tools/case_scikit-learn.py`](tools/case_scikit-learn.py)

```python
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.pipeline import make_pipeline
m = make_pipeline(CountVectorizer(), MultinomialNB()).fit(
    ["fee receipt","refund my payment","join the course","admission form"],
    ["accounts","accounts","admissions","admissions"])
print(m.predict(["I need a payment receipt","how to join"]))
```

Output from the Linux test run:

```text
['accounts' 'admissions']
```

**Check.** The two messages route to accounts and admissions.

#### fastapi

*Lite · Python wheel*

**Case.** The website needs one endpoint that answers admission questions.

File: [`tools/case_fastapi.py`](tools/case_fastapi.py)

```python
from fastapi import FastAPI
from fastapi.testclient import TestClient
app = FastAPI()
@app.get("/ask")
def ask(q: str):
    return {"answer": "Saturday 10 am" if "class" in q else None, "escalate": "class" not in q}
c = TestClient(app)
print(c.get("/ask", params={"q":"class time"}).json())
print(c.get("/ask").status_code)
```

Output from the Linux test run:

```text
{'answer': 'Saturday 10 am', 'escalate': False}
422
```

**Check.** A valid call returns JSON; a missing parameter returns 422.

#### uvicorn

*Lite · Python wheel*

**Case.** The endpoint must run on the office machine so the front desk can try it.

PowerShell, not run:

```powershell
uvicorn app:app --host 127.0.0.1 --port 8000 --reload
Invoke-RestMethod "http://127.0.0.1:8000/ask?q=class"
```

**Check.** The second command returns the JSON answer while the server window logs a 200.

**Cost and limits.** Drop --reload and add authentication before exposing it beyond the machine.

#### streamlit

*Lite · Python wheel*

**Case.** Counsellors want a screen to review escalated questions.

Steps, not run:

1. Save a file review.py that loads escalations.csv with pandas and shows it with st.dataframe.
2. Add st.text_area for the counsellor's reply and a st.button that appends it to replies.csv.
3. Run streamlit run review.py.

**Check.** A saved reply appears as a new row after a page refresh.

**Cost and limits.** Streamlit Community Cloud offers free hosting for public apps, with limits and sleep after inactivity.

#### langgraph

*Lite · Python wheel*

**Case.** The assistant needs an explicit branch to a human when confidence is low.

File: [`tools/case_langgraph.py`](tools/case_langgraph.py)

```python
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
```

Output from the Linux test run:

```text
answered escalated
```

**Check.** High score is answered, low score is escalated.

#### langchain

*Lite · Python wheel*

**Case.** Prompts are scattered as f-strings and nobody knows which version is live.

File: [`tools/case_langchain.py`](tools/case_langchain.py)

```python
from langchain_core.prompts import ChatPromptTemplate
p = ChatPromptTemplate.from_messages([("system","Answer only from: {context}"),("human","{q}")])
for m in p.invoke({"context":"Fee is 18000.","q":"Fee?"}).to_messages():
    print(m.type, "->", m.content)
```

Output from the Linux test run:

```text
system -> Answer only from: Fee is 18000.
human -> Fee?
```

**Check.** The context sits in the system message and the question in the human message.

#### mcp

*Lite · Python wheel*

**Case.** Any assistant in the studio should be able to look up a batch timetable through one standard tool.

File: [`tools/case_mcp.py`](tools/case_mcp.py)

```python
import asyncio
from mcp.server.mcpserver import MCPServer   # mcp 2.x
s = MCPServer("timetable")
@s.tool()
def batch_time(batch: str) -> str:
    """Return class time for a batch."""
    return {"A":"Sat 10:00","B":"Sun 10:00"}.get(batch,"unknown")
print([t.name for t in asyncio.run(s.list_tools())])
print(batch_time("A"))
```

Output from the Linux test run:

```text
['batch_time']
Sat 10:00
```

**Check.** The server lists batch_time and returns Sat 10:00.

**Cost and limits.** This is the mcp 2.x import. Version 1 code uses FastMCP; pin mcp<2 to keep running it.

#### pydantic-ai

*Lite · Python wheel*

**Case.** Model replies must always carry an answer, a source and a confidence.

File: [`tools/case_pydantic-ai.py`](tools/case_pydantic-ai.py)

```python
from pydantic import BaseModel, Field
from pydantic_ai import Agent
from pydantic_ai.models.test import TestModel
class Reply(BaseModel):
    answer: str
    source: str
    confidence: float = Field(ge=0, le=1)
agent = Agent(TestModel(), output_type=Reply)
print(type(agent.run_sync("Fee?").output).__name__)
```

Output from the Linux test run:

```text
Reply
```

**Check.** The output is a Reply object even with the offline test model.

#### onnxruntime

*Lite · Python wheel*

**Case.** A trained classifier must run on a front-desk PC without a training framework.

Steps, not run:

1. Export the model once to model.onnx from the training machine.
2. Load it with ort.InferenceSession("model.onnx", providers=["CPUExecutionProvider"]).
3. Run the same 50 inputs through the original and the ONNX model.

**Check.** Predictions match within a stated numeric tolerance.

#### pypdf

*Lite · Python wheel*

**Case.** The assistant needs page-numbered text from the prospectus PDF.

File: [`tools/case_pypdf.py`](tools/case_pypdf.py)

```python
from pypdf import PdfWriter, PdfReader
w = PdfWriter(); w.add_blank_page(595,842); w.add_blank_page(595,842); w.write("p.pdf")
r = PdfReader("p.pdf")
for n,page in enumerate(r.pages,1):
    print(n, repr(page.extract_text()))
```

Output from the Linux test run:

```text
1 ''
2 ''
```

**Check.** Two numbered pages; empty text warns that a scanned page needs OCR.

#### python-dotenv

*Lite · Python wheel*

**Case.** A trainee pasted a key into code; the studio wants keys out of source files.

File: [`tools/case_python-dotenv.py`](tools/case_python-dotenv.py)

```python
from dotenv import load_dotenv
import os
open("demo.env","w").write("GEMINI_MODEL=set-me\n")
load_dotenv("demo.env")
print(os.environ["GEMINI_MODEL"])
```

Output from the Linux test run:

```text
set-me
```

**Check.** The value loads, and .env is listed in .gitignore.

#### llama-index

*Full · Python wheel*

**Case.** Course notes across many files must be retrievable with their file names.

File: [`tools/case_llama-index.py`](tools/case_llama-index.py)

```python
from llama_index.core import Document
from llama_index.core.node_parser import SentenceSplitter
d = Document(text="Joins combine tables. "*60, metadata={"file":"week2.md"})
nodes = SentenceSplitter(chunk_size=64, chunk_overlap=8).get_nodes_from_documents([d])
print(len(nodes)>1, nodes[0].metadata["file"])
```

Output from the Linux test run:

```text
True week2.md
```

**Check.** Several chunks, each still knowing its file.

#### google-adk

*Full · Python wheel*

**Case.** A counsellor agent should call a fee tool instead of guessing figures.

Steps, not run:

1. Define a plain Python function get_fee(course) with a clear docstring.
2. Create an agent in an agent.py file and pass the function in its tools list, with the model name from an environment variable.
3. Try it with adk run and ask for a course that does not exist.

**Check.** The agent reports unknown course and invents no number.

**Cost and limits.** The kit is free; the model behind it may be free-tier or paid.

#### openvino

*Full · Python wheel*

**Case.** Inference must run faster on the studio's Intel laptops.

Steps, not run:

1. Convert model.onnx with openvino.convert_model.
2. Compile it for CPU with Core().compile_model.
3. Time 200 runs before and after, on mains power.

**Check.** A table of latency and agreement with the original outputs.

#### transformers

*Full · Python wheel*

**Case.** Feedback forms in free text need a first-pass sentiment tag.

Steps, not run:

1. Install into the AI lab only and pick a small model with a licence you have read.
2. Use pipeline("sentiment-analysis", model=chosen_id) and pin the revision.
3. Hand-label 50 comments and compare.

**Check.** Agreement with human labels is reported before the tags are used.

**Cost and limits.** The library is free; model licences differ and hosted inference may be paid.

#### sentence-transformers

*Full · Python wheel*

**Case.** "Money back" should retrieve the refund policy although no word matches.

Steps, not run:

1. Load a small embedding model with SentenceTransformer(model_id).
2. Encode policy paragraphs once and save the vectors.
3. Encode the query and rank with util.cos_sim.

**Check.** The refund paragraph ranks first for three paraphrases.

**Cost and limits.** The first run downloads the model.

#### ragas

*Full · Python wheel*

**Case.** Before launch the director asks how often answers stray from the sources.

Steps, not run:

1. Collect 30 rows of question, retrieved contexts, answer and reference.
2. Evaluate faithfulness and context recall.
3. Read every low-scoring row yourself.

**Check.** Release only if scores and the manual read both meet the agreed bar.

**Cost and limits.** Metrics that use a judge model incur that model's cost.

#### mlflow

*Full · Python wheel*

**Case.** Nobody remembers which settings produced last week's best score.

File: [`tools/case_mlflow.py`](tools/case_mlflow.py)

```python
import mlflow
mlflow.set_tracking_uri("sqlite:///mlf.db")
mlflow.set_experiment("helpdesk")
with mlflow.start_run():
    mlflow.log_param("floor",0.2); mlflow.log_metric("accuracy",0.9)
print(mlflow.search_runs()[["params.floor","metrics.accuracy"]])
```

Output from the Linux test run:

```text
  params.floor  metrics.accuracy
0          0.2               0.9
```

**Check.** The run table shows the parameter beside the score.

#### torch

*Full · Python wheel*

**Case.** The studio wants to understand training by fitting a tiny model itself.

Steps, not run:

1. Install the CPU build into the AI lab.
2. Fit y = 2x + 1 with nn.Linear and SGD for 500 steps after torch.manual_seed(0).
3. Print the learned weight and bias.

**Check.** Weight is close to 2 and bias close to 1.

#### docling

*Full · Python wheel*

**Case.** A scanned syllabus with tables must become structured Markdown.

Steps, not run:

1. Run docling syllabus.pdf --to md in the AI lab.
2. Compare three tables cell by cell with the original.
3. Record pages that failed.

**Check.** Table cells match; failures are listed, not silently kept.

**Cost and limits.** First use downloads models.

#### tensorflow

*Full · Python wheel*

**Case.** A partner college teaches with Keras and shares a saved model.

Steps, not run:

1. Install into a separate environment to avoid version clashes with PyTorch.
2. Load with tf.keras.models.load_model after confirming the file's origin.
3. Evaluate on the partner's test set.

**Check.** Reported accuracy matches the partner's figure within tolerance.

**Cost and limits.** Native Windows GPU support is limited; check current vendor guidance.

### Free tier

#### google-genai

*Lite · Python wheel*

**Case.** A zero-budget prototype must answer from a public brochure.

Steps, not run:

1. Create a key in Google AI Studio and set GEMINI_API_KEY and GEMINI_MODEL.
2. Call genai.Client().models.generate_content(model=os.environ["GEMINI_MODEL"], contents=prompt).
3. Handle rate-limit errors with a wait and one retry.

**Check.** The prototype works within the free limits and fails politely beyond them.

**Cost and limits.** Use public material only on the free tier, since that content may be used to improve products.

### Paid

#### openai

*Lite · Python wheel*

**Case.** A pilot compares a hosted model against the local baseline on 20 admission questions.

Steps, not run:

1. Set OPENAI_API_KEY and OPENAI_MODEL as user environment variables.
2. Create client = OpenAI() and call client.responses.create(model=os.environ["OPENAI_MODEL"], input=prompt).
3. Log tokens used from the response and stop the run at a fixed rupee budget.

**Check.** The log holds 20 answers with token counts, and no key appears in any file.

**Cost and limits.** The Python library is free; API calls are billed.

#### anthropic

*Lite · Python wheel*

**Case.** Long prospectus pages must be summarised into five checked facts.

Steps, not run:

1. Set ANTHROPIC_API_KEY and ANTHROPIC_MODEL.
2. Call Anthropic().messages.create(model=os.environ["ANTHROPIC_MODEL"], max_tokens=500, messages=[...]).
3. Ask for each fact with the exact sentence that supports it, then verify each sentence exists in the page with Python.

**Check.** Any fact whose quoted sentence is absent from the source is rejected.

**Cost and limits.** The library is free; API use is paid, apart from a small trial credit.

## Pitfalls

- Keep model names and keys in environment variables, because providers retire model IDs
- Never send learner personal data to a free tier that reuses content
- A fluent answer without a source is a failure, not a success

## Checkpoint

1. Why test retrieval separately from the model?
2. What does the escalation branch protect?
3. Where do API keys live?

<details><summary>Answers</summary>

1. A wrong passage guarantees a wrong answer, and retrieval can be tested cheaply and repeatably.
2. Users, from confident invention when evidence is missing.
3. In environment variables or a secret store, never in the repository.

</details>
