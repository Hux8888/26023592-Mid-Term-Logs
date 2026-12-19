# Write your code here
a=input()
listnum=[]
num=0

for i in a:
  listnum.append(int(i))

def checksmallestnum(list):
  smallest=99999999
  smallestspot=0
  for i in range(0,len(list)):
    if list[i] <= smallest: #u tien lay ben phai hon
      smallest=list[i]
      smallestspot=i

  return smallest, smallestspot
    
smallest, smallestspot = checksmallestnum(listnum)

for i in range(0,len(listnum)):
  if listnum[i] > smallest and i < smallestspot:
    listnum[i], listnum[smallestspot] = listnum[smallestspot], listnum[i]
    break
    

if listnum[0]==0:
  listnum.remove(0)

for i in listnum:
  num = num*10 + i

print(num)