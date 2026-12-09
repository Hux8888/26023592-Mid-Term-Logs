# Write your code here
listnum=list[map(int, input().split())]
total=0
for num in range(1,len(listnum)):
  total+=listnum[num]
print(total)