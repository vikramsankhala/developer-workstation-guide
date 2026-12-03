import pandas as pd, pandera.pandas as pa
s=pa.DataFrameSchema({"roll":pa.Column(int,unique=True)})
try: s.validate(pd.DataFrame({"roll":[1,1]}))
except pa.errors.SchemaError as e: print("rejected")
