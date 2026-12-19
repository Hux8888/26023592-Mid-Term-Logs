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

while len(newlist) < len(original):
  
print(newlist)