# Write your code here
num=int(input())
hopso=[]
current=[]
longest=[]

def checknguyento(n):
  if n<=1:
    return False
  else:
    for i in range(2,n):
      if n%i==0:
        return False
    return True

for i in range(2,num+1):
  if checknguyento(i)==False:
    hopso.append(i)

current=[hopso[0]]
longest=[]

if len(hopso)>1:
 for i in range(1,len(hopso)):
    if hopso[i] - hopso[i-1] == 1:
      current.append(hopso[i])
    else:
      current=[hopso[i]]
    if len(current)>len(longest):
      longest=current.copy()
else:
  longest=hopso
    
for i in longest:
  print(i, end=", ")
  