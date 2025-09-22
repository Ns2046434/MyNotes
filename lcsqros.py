from Bio import SeqIO

l = []
id_list = []

with open('rosalind_lcsq.txt') as handle:
    for record in SeqIO.parse(handle, "fasta"):
        l.append(str(record.seq))
        id_list.append(str(record.id))

s = l[0]
t = l[1] 
n = len(s)
m = len(t)
dp = [[""] * (m+1) for _ in range(n+1)]
    
for i in range(1, n+1):
    for j in range(1, m+1):
        if s[i-1] == t[j-1]:
                dp[i][j] = dp[i-1][j-1] + s[i-1]
        else:
                dp[i][j] = max(dp[i-1][j], dp[i][j-1], key=len)

print(dp[n][m])