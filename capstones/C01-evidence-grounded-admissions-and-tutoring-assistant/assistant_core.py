import sqlite3
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

SOURCES = {"fees.md":"The data course fee is 18000 rupees payable in two instalments",
           "time.md":"Weekend classes run Saturday and Sunday from 10 am to 1 pm",
           "cert.md":"A certificate needs 75 percent attendance and a passed project"}
names = list(SOURCES); vec = TfidfVectorizer(stop_words="english")
M = vec.fit_transform(SOURCES.values())
db = sqlite3.connect(":memory:")
db.execute("create table log(q text, source text, score real, status text)")

def ask(q, floor=0.25):
    s = cosine_similarity(vec.transform([q]), M)[0]; i = int(s.argmax())
    status = "answered" if s[i] >= floor else "escalated"
    src = names[i] if status == "answered" else None
    db.execute("insert into log values(?,?,?,?)", (q, src, float(s[i]), status))
    return (SOURCES[src], src) if src else (None, None)

GOLD = [("What is the course fee?","fees.md"),("When are weekend classes?","time.md"),
        ("How do I get a certificate?","cert.md"),("Is there a hostel?",None),("Do you sponsor visas?",None)]
right = sum(ask(q)[1] == want for q, want in GOLD)
invented = sum(ask(q)[1] is not None for q, want in GOLD if want is None)
print(f"correct {right}/{len(GOLD)}  invented {invented}")
assert invented == 0, "release blocked"
