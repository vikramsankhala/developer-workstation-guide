from owlready2 import get_ontology, Thing
o=get_ontology("urn:mgs:onto#")
with o:
    class Concept(Thing): pass
    class neededFor(Concept >> Concept): pass
r=Concept("ratio"); p=Concept("percentage"); r.neededFor=[p]
print([c.name for c in r.neededFor])
