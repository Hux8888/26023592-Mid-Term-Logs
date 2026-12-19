# Write your code here
data1=list(map(int, input().split()))
data2=list(map(int, input().split()))        

newlist=[]

def checkorderup(list):
  for i in range(0,len(list)-2):
    if not list[i] < list[i+1]:
       return False
  return True 
  
def checkorderdown(list):
  for i in range(0,len(list)-2):
    if not list[i+1] < list[i]:
       return False
  return True   

posdata1=0
posdata2=0

while posdata1 <= len(data1)-1 and posdata2 <= len(data2)-1:
  if checkorderup(data1)==True and checkorderup(data2)==True:
    if data1[posdata1] <= data2[posdata2]:
      newlist.append(data1[posdata1])
      posdata1+=1
    else:
      newlist.append(data2[posdata2])
      posdata2+=1
  else:
    if data1[posdata1] >= data2[posdata2]:
      newlist.append(data1[posdata1])
      posdata1+=1
    else:
      newlist.append(data2[posdata2])
      posdata2+=1
      
while posdata1 <= len(data1)-1:
  newlist.append(data1[posdata1])
  posdata1+=1

while posdata2 <= len(data2)-1:
  newlist.append(data1[posdata2])
  posdata2+=1

print(*newlist)