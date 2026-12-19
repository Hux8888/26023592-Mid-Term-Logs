nums=eval(input())
m=int(input())

maxsum=0
for i in range(0,len(nums)-1):
  mang=sum(nums[i:i+1])%m
  if mang > maxsum:
    maxsum=mang

print(maxsum)
  