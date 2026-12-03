import pandas as pd, re
rows = [
 ("10.1/aa","AI tutors for adult learners: a trial",2024),
 ("10.1/AA","AI Tutors for Adult Learners: A Trial",2024),
 ("","Chatbots in primary school",2023),
 ("10.1/bb","Adult numeracy with intelligent tutoring",2021),
 ("","Adult numeracy with intelligent tutoring.",2021)]
df = pd.DataFrame(rows, columns=["doi","title","year"])
df["key"] = df.title.str.lower().apply(lambda s: re.sub(r"[^a-z0-9]","",s))
unique = df.sort_values("doi", ascending=False).drop_duplicates("key")
unique = unique.assign(decision=unique.title.str.contains("adult", case=False).map({True:"include",False:"exclude: not adults"}))
print("found", len(df), "unique", len(unique))
print(unique[["title","decision"]].to_string(index=False))
