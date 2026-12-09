# Write your code here
num=int(input())
souoc=0
listuoc=[]
for i in range(1,num+1):
  if num%i==0:
    souoc+=1
    listuoc.append(i)
print(souoc)
print(*listuoc)