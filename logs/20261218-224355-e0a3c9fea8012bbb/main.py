# Write your code here
a=input()
listnum=[]
num=0
#replaced=False

for i in a:
  listnum.append(int(i))

def checksmallestnum(list):
  smallest=99999999
  smallestspot=0
  for i in range(0,len(list)-1):
    if list[i] < smallest:
      smallest=list[i]
      smallestspot=i

  return smallest, smallestspot
    
smallest, smallestspot =checksmallestnum(listnum)
print(smallest)

for i in range(0,len(listnum)-1):
  if listnum[i] > smallest and i > smallestspot:
    listnum[i], listnum[smallestspot] = listnum[smallestspot], listnum[i]
    break
    

if listnum[0]==0:
  listnum.remove(0)

for i in listnum:
  num = num*10 + i

print(num)