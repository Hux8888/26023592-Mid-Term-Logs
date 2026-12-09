nums = tuple(map(int, input().split()))
even=[]
odd=[]
for i in nums:
  if i%2==0:
    even.append(i)
  else:
    odd.append(i)
 
eventuple=tuple(even)
oddtuple=tuple(odd)
print(eventuple)
print(oddtuple)