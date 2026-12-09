# Write your code here
n=int(input())
Sk=0
k=0

if n<=1:
  print("Khong ton tai k")
else:
 while Sk+k+1 < n: 
  k=k+1 
  Sk=Sk+k
 print(f"{k} {Sk}")