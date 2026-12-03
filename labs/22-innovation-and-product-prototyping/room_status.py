import json, random
random.seed(3)

def status(readings, hold=3):
    state, quiet, out = "free", 0, []
    for r in readings:
        if r["motion"]: state, quiet = "busy", 0
        else:
            quiet += 1
            if quiet >= hold: state = "free"
        out.append(state)
    return out

feed = [{"motion": m, "temp": round(27+random.random(),1)} for m in [0,1,0,0,1,0,0,0,0]]
for r, s in zip(feed, status(feed)):
    print(json.dumps({"topic":"mgs/room1/status","motion":r["motion"],"temp":r["temp"],"state":s}))
