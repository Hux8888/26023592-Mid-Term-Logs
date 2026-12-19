# Write your code here
original=list(map(int, input().split()))
newlist=[]
evenlist=[]
oddlist=[]
evenspotlist=[]

for i in range(0,len(original)):
  if original[i]%2==0:
    evenlist.append(original[i])
    evenspotlist.append(i)
  else:
    oddlist.append(original[i])

oddlist=sorted(oddlist)

spot=0
even=0
odd=0

while len(newlist) < len(original):
  if spot in evenspotlist:
    newlist.append(evenlist[even])
    even+=1
  else:
    newlist.append(oddlist[odd])
    odd+=1
  spot+=1
  
print(*newlist)