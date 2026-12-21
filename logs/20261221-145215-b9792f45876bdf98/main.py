nums=list(map(int, input().split()))
newlist=[]
smallestdigit=999999999

def totaldigit(n):
  totaldigit=0
  for i in str(n):
    totaldigit+=int(i)
  return totaldigit

for i in range(0,len(nums)):
  for j in range(i,len(nums)):
    if totaldigit(nums[i]) > totaldigit(nums[j]):
      nums[i], nums[j] = nums[j], nums[i]

for i in range(0,len(nums)):
  for j in range(i,len(nums)):
    if nums[i] > nums[j] and totaldigit(nums[i]) == totaldigit(nums[j]):
      nums[i], nums[j] = nums[j], nums[i]     


print(*newlist)
  
  
    