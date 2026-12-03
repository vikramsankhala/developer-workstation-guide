import networkx as nx
g=nx.DiGraph([("B","A"),("C","A"),("D","A"),("D","B")])
pr=nx.pagerank(g); print(max(pr,key=pr.get), g.in_degree("A"))
