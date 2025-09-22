from Bio import SeqIO

l = []
id_list = []

with open('rosalind_edit.txt') as handle:
    for record in SeqIO.parse(handle, "fasta"):
        l.append(str(record.seq))
        id_list.append(str(record.id))

s = l[0]
t = l[1]
n = len(s)
m = len(t)
matrix = [[0] * (m+1) for _ in range(n+1)]

for i in range(1, n+1):
    matrix[i][0] = i
for j in range(1, m+1):
    matrix[0][j] = j
    
for i in range(1, n+1):
    for j in range(1, m+1):
        c = 0 if s[i-1] == t[j-1] else 1
        matrix[i][j] = min(matrix[i-1][j-1] + c, matrix[i-1][j] + 1, matrix[i][j-1] + 1)
                           #substitution         deletion              insertion 

print(matrix[n][m])