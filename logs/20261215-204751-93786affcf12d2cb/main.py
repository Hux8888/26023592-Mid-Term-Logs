N, M=map(int, input().split())
listnum=list(map(int, input().split()))
smallests=[]

if N==M:
 for i in range(0,N):
  smallestnum=9999999
  if listnum[i] < smallestnum:
      smallestnum=listnum[i]
  smallests.append(smallestnum)
else: 
 for i in range(0,N-M+1):
  for j in range(i,i+M):
    smallestnum=9999999
    if listnum[j] < smallestnum:
      smallestnum=listnum[j]
    smallests.append(smallestnum)

print(*smallests)
