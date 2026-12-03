import networkx as nx
g=nx.DiGraph([("motivation","course"),("motivation","score"),("course","score"),("manager","course")])
print(nx.ancestors(g,"course") & nx.ancestors(g,"score"))
