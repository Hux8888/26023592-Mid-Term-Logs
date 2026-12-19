nums=list(map(int,input().strip("[]").split(",")))
listthing=[]

print(len(nums))
for i in range(0,len(nums)):
  total=0
  for j in range(0,nums[i]):
    print(nums[i])
    if nums[i] > nums[j]:
      total+=1
  listthing.append(total)

print(listthing)