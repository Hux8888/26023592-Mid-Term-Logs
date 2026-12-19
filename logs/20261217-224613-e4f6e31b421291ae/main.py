nums=list(map(int, input().split()))
k=int(input())
total=0

def checkchuso(num, k):
  if len(str(num))==k:
    return True
  else:
    return False

for i in nums:
  if checkchuso(i, k)==True:
    total+=i

print(total)