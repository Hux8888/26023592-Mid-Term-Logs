N, M=map(int, input().split())
listnum=list(map(int, input().split()))
smallests=[]

for i in range(0,N-M-1):
  for j in range(i,M+i-1):
    smallestnum=999999999
    if listnum[j] < smallestnum:
      smallestnum=listnum[j]
    smallests.append(smallestnum)

print(*smallests)
