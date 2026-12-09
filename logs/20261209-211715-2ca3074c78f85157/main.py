# Write your code here
a=float(input())
b=float(input())
result=0
if a==0 and b==0:
  print("Vo so nghiem")
elif a==0 and b!=0:
  print("Vo nghiem")
else:
  result=-b/a
  print(f"{result:.2f}")