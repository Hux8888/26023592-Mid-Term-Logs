# Write your code here
numlist= list(map(int, input().split()))
current=[numlist[0]]
longest=current

for i in range(1,len(numlist)):
  if numlist[i] >= current[-1]:
    current.append(numlist[i])
  else:
    current=[numlist[i]]

  if len(current) > len(longest):
    longest=current.copy()

# ko biet co gi sai lam
  
print(*longest)