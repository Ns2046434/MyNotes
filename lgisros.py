filein = open('rosalind_lgis.txt', encoding = 'UTF-8')
n = int(filein.readline())
perm = list(map(int,filein.readline().split(' ')))
    
matrix = []
matrix_list = []

for i in range(0, n): #LIS
    matrix.append(1)
    matrix_list.append([perm[i]])
    for j in range(0, i):
        if perm[j] < perm[i]:
            matrix[i] = max(matrix[i], matrix[j] + 1)
            if len(matrix_list[i]) <= len(matrix_list[j]):
                matrix_list[i] = matrix_list[j] + [perm[i]]
    
out = ''
for elem in matrix_list[matrix.index(max(matrix))]:
    out = out + str(elem) + ' '
out = out[0:len(out)-1] + '\n'

matrix = []
matrix_list = []

for i in range(0, n): #LDS
    matrix.append(1)
    matrix_list.append([perm[i]])
    for j in range(0, i):
        if perm[j] > perm[i]:
            matrix[i] = max(matrix[i], matrix[j] + 1)
            if len(matrix_list[i]) <= len(matrix_list[j]):
                matrix_list[i] = matrix_list[j] + [perm[i]]

for elem in matrix_list[matrix.index(max(matrix))]:
    out = out + str(elem) + ' '
out = out[0:len(out)-1]
print(out)
    
filein.close()