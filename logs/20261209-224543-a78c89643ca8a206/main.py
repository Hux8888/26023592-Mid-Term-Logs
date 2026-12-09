# Write your code here
data=list(input().split())
diction = {}
dataword=[]
datanum=[]
k = int(input())

for i in data:
  if i.isdigit() or (i.startswith("-") and i[1:].isdigit()):
    datanum.append(int(i))
  else:
    dataword.append(i)

for i in range(0,len(dataword)):
  if datanum[i] > k:
    diction[dataword[i]] = datanum[i]

print(diction)