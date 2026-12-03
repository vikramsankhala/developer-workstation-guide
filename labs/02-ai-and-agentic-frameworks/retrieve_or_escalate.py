from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

docs = ["The fee for the data course is 18000 rupees, payable in two instalments.",
        "Classes run on Saturday and Sunday from 10 am to 1 pm.",
        "A certificate needs 75 percent attendance and a passed project."]
vec = TfidfVectorizer(stop_words="english").fit(docs)
index = vec.transform(docs)

def answer(question, floor=0.2):
    scores = cosine_similarity(vec.transform([question]), index)[0]
    best = scores.argmax()
    if scores[best] < floor:
        return "ESCALATE to a counsellor"
    return f"[source {best}] {docs[best]}"

print(answer("What is the fee for the data course?"))
print(answer("Do you offer hostel rooms?"))
