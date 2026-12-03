from sklearn.feature_extraction.text import CountVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.pipeline import make_pipeline
m = make_pipeline(CountVectorizer(), MultinomialNB()).fit(
    ["fee receipt","refund my payment","join the course","admission form"],
    ["accounts","accounts","admissions","admissions"])
print(m.predict(["I need a payment receipt","how to join"]))
