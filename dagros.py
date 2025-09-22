import networkx as nx
import numpy as np

filein = open('rosalind_dag.txt', encoding = 'UTF-8')
k = int(filein.readline())
graphs = []
while True:
    line = filein.readline()
    if not line:
        break
    if line.strip() == "":
        n = int(filein.readline().split()[0]) 
        G = nx.DiGraph()
        G.add_nodes_from(range(1, n+1))
        graphs.append(G)
    else:
        u, v = map(int, line.split())
        graphs[-1].add_edge(u, v)

res = ["1" if nx.is_directed_acyclic_graph(G) else "-1" for G in graphs]

out=''
for elem in res:
    out = out + elem + ' '
out = out[0:len(out)-1]

print(out)
filein.close()