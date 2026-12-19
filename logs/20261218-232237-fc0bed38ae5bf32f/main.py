numlist=list(map(int, input().split()))
longestuplist=[]

for i in range(0,len(numlist)-1):
  temp=[numlist[i]]
  for j in range(i+1,len(numlist)-1):
    if numlist[j+1] >= numlist[j] and numlist[j+2] >=numlist[j+1]:
      temp.append(numlist[j])

  if len(temp) > len(longestuplist):
    longestuplist=temp.copy()
    print(longestuplist)

print(*longestuplist)