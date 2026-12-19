nums=eval(input())
m=int(input())

maxsum=0
for i in range(0,len(nums)):
  for j in range(i,len(nums)):
    mang=sum(nums[i:j])%m
    if mang > maxsum:
      maxsum=mang
 
print(maxsum)
  