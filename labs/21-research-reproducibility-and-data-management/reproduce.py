import hashlib, json, pandas as pd, pandera.pandas as pa

pd.DataFrame({"id":[1,2,3],"score":[72,38,90]}).to_csv("scores.csv", index=False)
digest = hashlib.sha256(open("scores.csv","rb").read()).hexdigest()
schema = pa.DataFrameSchema({"id": pa.Column(int, unique=True),
                             "score": pa.Column(int, pa.Check.in_range(0,100))})
df = schema.validate(pd.read_csv("scores.csv"))
result = {"input_sha256": digest[:16], "n": len(df), "mean": round(float(df.score.mean()),2)}
json.dump(result, open("result.json","w"), indent=1)
print(result)
bad = df.copy(); bad.loc[0,"score"] = 140
try: schema.validate(bad)
except pa.errors.SchemaError: print("bad data rejected")
