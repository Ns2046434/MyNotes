from Bio import SeqIO
import networkx as nx

l = []
id_list = []

with open('rosalind_grph.txt') as handle:
    for record in SeqIO.parse(handle, "fasta"):
        l.append(str(record.seq))
        id_list.append(str(record.id))

DG = nx.DiGraph()
k = 3

for i in range(0,len(l)):
    DG.add_node(id_list[i])
    DG.nodes[id_list[i]]['dna'] = l[i]

for node1 in DG.nodes:
    for node2 in DG.nodes:
        if node1 == node2:
            continue
        if DG.nodes[node1]["dna"][-3::] == DG.nodes[node2]["dna"][0:3]:
            DG.add_edge(node1, node2)

for node1 in DG.nodes:
    for node2 in DG.successors(node1):
        out = node1 + ' ' + node2
        print(out)