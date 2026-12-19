# Write your code here
data1=list(map(int, input().split()))
data2=list(map(int, input().split()))        

newlist=[]

def checkorder(list):
  for i in range(0,len(list)-2):
    if not list[i] < list[i+1]:
       break
    if i==len(list)-1:
       return "up"

print(checkorder(data1))
print(checkorder(data2))