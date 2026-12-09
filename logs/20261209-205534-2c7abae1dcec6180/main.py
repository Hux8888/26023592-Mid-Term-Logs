# Write your code here
num=int(input())
start, next = 1, 1
pos=1

if num<=0:
  print("Nhap so nguyen duong")
else:
 while next<=num:
  start, next = next, start + next
  pos+=1
 print(f"{start} {pos}")