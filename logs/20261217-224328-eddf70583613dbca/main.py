nums=list(map(int, input().split()))
k=int(input())
total=0

def checkchuso(num, k):
  temp=num
  digit=0
  while temp>0:
    temp=temp%10
    digit+=1
  if digit==k:
    return True
  else:
    return False

for i in nums:
  if checkchuso(i, k)==True:
    total+=i

print(total)