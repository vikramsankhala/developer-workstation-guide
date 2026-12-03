import json, sqlite3
db = sqlite3.connect(":memory:"); db.execute("create table r(t int, motion int, temp real, state text)")
state = {"quiet":0,"occ":"free","last":None}
def ingest(t, motion, temp):
    if not -10 <= temp <= 60: return "rejected: sensor range"
    state["quiet"] = 0 if motion else state["quiet"] + (t - (state["last"] or t))
    if motion: state["occ"] = "busy"
    elif state["quiet"] >= 600: state["occ"] = "free"
    state["last"] = t; db.execute("insert into r values(?,?,?,?)",(t,motion,temp,state["occ"]))
    return state["occ"]
def display(now): return "OFFLINE" if now - state["last"] > 120 else state["occ"].upper()
for minute in range(0,16):
    ingest(minute*60, 1 if minute in (1,3) else 0, 29.5 + minute*0.1)
print("minute 15:", display(15*60))
print("sensor silent for 5 min:", display(20*60))
print(ingest(1300, 0, 85.0))
print("rows stored", db.execute("select count(*) from r").fetchone()[0])
