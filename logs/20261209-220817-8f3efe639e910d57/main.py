# Write your code here
listnum=list(map(int, input().split()))
total=0
for num in range(2,len(listnum) - 1):
  if listnum[num] > listnum[num-1] and listnum[num] > listnum[num+1]:
   total+=listnum[num]
print(total)