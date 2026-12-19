# Write your code here
original=list(map(int, input().split()))
k=int(input())
newlist=[]
checkedlist=[]
otherlist=[]
checkedspotlist=[]

def checkdigits(n, k):
  if len(str(n))==k:
    return True
  else:
    return False
  
for i in range(0,len(original)):
  if checkdigits(original[i], k)==True:
    checkedlist.append(original[i])
    checkedspotlist.append(i)
  else:
    otherlist.append(original[i])

checkedlist=sorted(checkedlist)

spot=0
checked=0
other=0

while len(newlist) < len(original):
  if spot in checkedspotlist:
    newlist.append(checkedlist[checked])
    checked+=1
  else:
    newlist.append(otherlist[other])
    other+=1
  spot+=1
  
print(*newlist)