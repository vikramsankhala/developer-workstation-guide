import networkx as nx
g = nx.DiGraph([("Python","Stats"),("Stats","ML"),("Python","ML")])
print(nx.is_directed_acyclic_graph(g), list(nx.topological_sort(g)))
