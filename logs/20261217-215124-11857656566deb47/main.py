# Write your code here
nums=list(map(int, input().split()))
removed=0

for i in set(nums):
  counted = nums.count(i)
  if i==0:
    removed+=counted
  if counted>i:
    removed+=counted-i

print(removed)