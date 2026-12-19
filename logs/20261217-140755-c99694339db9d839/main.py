nums=list(map(int, input().strip("[]").split(",")))
m=int(input())

maxsum=0
for i in range(0,len(nums)-2):
  mang=sum(nums[i,i+1])%m
  if mang > maxsum:
    maxsum=mang

print(maxsum)
  