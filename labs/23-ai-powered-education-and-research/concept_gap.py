from rdflib import Graph, Namespace
EX = Namespace("urn:mgs:")
g = Graph()
for a, b in [("fractions","ratio"),("ratio","percentage"),("percentage","interest")]:
    g.add((EX[a], EX.neededFor, EX[b]))
mastered = {"fractions"}
q = """SELECT ?pre WHERE { ?pre (<urn:mgs:neededFor>)+ <urn:mgs:interest> . }"""
need = {str(r.pre).split(":")[-1] for r in g.query(q)}
order = ["fractions","ratio","percentage"]
gap = [c for c in order if c in need and c not in mastered]
print("missing before interest:", gap)
print("teach next:", gap[0] if gap else "interest")
