import networkx as nx
import numpy as np

filein = open('rosalind_deg.txt', encoding = 'UTF-8')
n = int(filein.readline().split(' ')[0])

G = nx.Graph()
nodes = np.arange(1, n + 1)
G.add_nodes_from(nodes)
edges = []

for line in filein:
    line = line.replace('\n', '')
    nodes = line.split(' ')
    edge =  (int(nodes[0]), int(nodes[1]))
    edges.append(edge)
G.add_edges_from(edges)

res = [G.degree(i) for i in range(1, n + 1)]

out = ''
for elem in res:
    out = out + str(elem) + ' '
out = out[0:len(out)-1]

filein.close()
print(out)