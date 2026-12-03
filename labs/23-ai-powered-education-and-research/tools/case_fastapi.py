from fastapi import FastAPI
from fastapi.testclient import TestClient
app=FastAPI()
@app.get("/next")
def nxt(mastered: str=""):
    order=["fractions","ratio","percentage"]; done=set(mastered.split(","))
    return {"next": next((c for c in order if c not in done),"interest")}
print(TestClient(app).get("/next?mastered=fractions").json())
