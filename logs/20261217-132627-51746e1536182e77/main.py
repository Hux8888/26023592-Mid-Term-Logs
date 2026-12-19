# Write your code here
longlist=eval(input())
totallist=[]

for i in range(0,len(longlist)):
  locallonglist=longlist=[i]
  for j in range(0,len(locallonglist)):
    totallist.append(locallonglist[j])

print(*totallist)
