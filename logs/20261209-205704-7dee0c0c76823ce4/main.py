# Write your code here
num=int(input())
start, next = 0, 1
loop=1

while True:
  if start==num:
    print(loop)
    break
  elif start>num:
    print("invalid")
    break
  start, next = next, start + next
  loop+=1