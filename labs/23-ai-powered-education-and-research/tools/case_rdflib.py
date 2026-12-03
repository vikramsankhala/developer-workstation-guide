from rdflib import Graph, URIRef
g=Graph(); g.add((URIRef("urn:mgs:ratio"),URIRef("urn:mgs:neededFor"),URIRef("urn:mgs:percentage")))
t=g.serialize(format="turtle"); print(len(Graph().parse(data=t,format="turtle")))
