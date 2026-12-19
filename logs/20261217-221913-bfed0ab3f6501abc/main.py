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
  for i in range(1,len(list)-1):
    if not list[i-1] < list[i]:
       return False
  return True   
  
print(checkorderup(data1))
print(checkorderup(data2))
print(checkorderdown(data1))
print(checkorderdown(data2))