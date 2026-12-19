# Write your code here
num=int(input())
hopso=[]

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

print(hopso)