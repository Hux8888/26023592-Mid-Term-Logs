# Write your code here
numlist= list(map(int, input().split()))
seq=[[x] for x in numlist]

for i in range(0,len(numlist)):
 for j in range(0, i):
   if numlist[j] <= numlist[i] and len(seq[j]) + 1 >= len(seq[i]):
     seq[i] = seq[j] + [numlist[i]]

print(*max(seq, key=len))