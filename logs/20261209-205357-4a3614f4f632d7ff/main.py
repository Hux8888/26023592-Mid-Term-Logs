# Write your code here
num=int(input())
if num<=0:
  print(f"{num} khong phai so nguyen duong")
else:
  for i in range(1,10+1):
    print(num*i)