nums=list(map(int, input().split()))
maxlength=0
total=0
for i in set(nums):
  if i+1 in nums:
    total = nums.count(i) + nums.count(i+1)
    if total > maxlength:
      maxlength=total

print(maxlength)
