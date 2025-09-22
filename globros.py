blos = open('BLOSUM.txt', encoding = 'UTF-8')
blosum = []
for line in blos:
    blosum.append(line.replace('\n', '').split(' '))
blos.close()

col = []
for line in blosum:
    col.append(line[0])

def getBlosum(c1, c2):
    i = blosum[0].index(c1)
    j = col.index(c2)
    return int(blosum[i][j])


from Bio import SeqIO

l = []
id_list = []

with open('rosalind_grph.txt') as handle:
    for record in SeqIO.parse(handle, "fasta"):
        l.append(str(record.seq))
        id_list.append(str(record.id))

s = l[0]
t = l[1]
pgap = -5 

n = len(s)
m = len(t)
matrix = [[0] * (m + 1) for _ in range(n + 1)]
for i in range(1, n + 1):
    matrix[i][0] = i * pgap
for j in range(1, m + 1):
    matrix[0][j] = j * pgap
for i in range(1, n + 1):
    for j in range(1, m + 1):
        match = matrix[i - 1][j - 1] + getBlosum(s[i - 1], t[j - 1])
        delete = matrix[i - 1][j] + pgap
        insert = matrix[i][j - 1] + pgap
        matrix[i][j] = max(match, delete, insert)

print(matrix[-1][-1])