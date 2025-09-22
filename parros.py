filein = open('rosalind_par.txt', encoding = 'UTF-8')

n = int(filein.readline())
A = filein.readline().replace('\n','').split(' ')
B = []
L = []
G = []
num = int(A[0]) 

for i in range(0,n):
    if int(A[i]) < num:
        L.append(A[i])
    else:
        G.append(A[i])

B = L + G
    

out = ''
for elem in B:
    out = out + ' ' + str(elem)

out = out[1::]

fileout = open('rosalind_par_sol.txt', 'w', encoding = 'UTF-8')
fileout.write(out)
filein.close()
fileout.close()
print(out)

