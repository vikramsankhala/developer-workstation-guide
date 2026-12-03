from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
tr=["adult tutoring trial","adult learners numeracy","crop disease images","bridge vibration"]
v=TfidfVectorizer().fit(tr)
m=LogisticRegression().fit(v.transform(tr),[1,1,0,0])
new=["tutoring adult workers","turbine vibration"]
print(m.predict_proba(v.transform(new))[:,1].round(2))
