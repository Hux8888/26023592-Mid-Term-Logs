# Write your code here
original=list(map(int, input().split()))
newlist=[]
evenspotlist=[]
oddspotlist=[]

for i in range(0,len(original)):
  if i%2==0:
    evenspotlist.append(original[i])
  else:
    oddspotlist.append(original[i])

evenspotlist=evenspotlist.sorted()

spot=0
even=0
odd=0
while len(newlist) < len(original):
  if spot%2==0:
    newlist.append(evenspotlist[even])
    even+=1
  else:
    newlist.append(oddspotlist[odd])
    odd+=1
  spot+=1
print(newlist)