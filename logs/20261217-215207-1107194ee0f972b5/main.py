# Write your code here
nums=list(map(int, input().split()))
removed=0

for i in set(nums):
  counted = nums.count(i)
  if i==0 or counted < i:
    removed+=counted
  elif counted>i:
    removed+=counted-i

print(removed)