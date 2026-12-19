numlist=list(map(int, input().split()))
temp=[]
longestuplist=[]

for i in range(0,len(numlist)-1):
  for j in range(i,len(numlist)):
    if numlist[j] <= numlist[j+1]:
      temp.append(numlist[j])

  if len(temp) > len(longestuplist):
    longestuplist=temp.copy()
  
  temp.clear()

print(*longestuplist)