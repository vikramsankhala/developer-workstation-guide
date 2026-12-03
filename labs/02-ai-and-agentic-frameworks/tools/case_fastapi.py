from fastapi import FastAPI
from fastapi.testclient import TestClient
app = FastAPI()
@app.get("/ask")
def ask(q: str):
    return {"answer": "Saturday 10 am" if "class" in q else None, "escalate": "class" not in q}
c = TestClient(app)
print(c.get("/ask", params={"q":"class time"}).json())
print(c.get("/ask").status_code)
