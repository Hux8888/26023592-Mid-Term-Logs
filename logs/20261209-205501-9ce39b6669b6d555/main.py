num=int(input())
start, next = 0, 1

for i in range(1,num+1):
  start, next = next, start + next
print(f"{start}")