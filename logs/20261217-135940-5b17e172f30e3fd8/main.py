nums=list(map(int,input().strip("[]").split(",")))
listthing=[]

for i in range(0,len(nums)-1):
  total=0
  for j in range(i,len(nums)-1):
    if nums[i] > nums[j]:
      total+=1
  listthing.append(total)

print(listthing)