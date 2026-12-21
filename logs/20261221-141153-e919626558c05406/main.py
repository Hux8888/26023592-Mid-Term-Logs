import math
a = float(input())
b = float(input())
c = float(input())

delta=b**2-(4*a*c)
nokep=0
no1=0
no2=0

if a==b==c==0:
  print("Vo so nghiem")
elif delta < 0 or a==b==0:
  print("Vo nghiem")
elif a==0 and b!==0 and c!==0:
  print(f"Nghiem x = {(-c/b):.2f}")
elif delta==0:
  nokep=b/(2*a)
  print(f"Nghiem x = {nokep:.2f}")
elif delta>0:
  no1=(-b-math.sqrt(delta))/(2*a)
  no2=(-b+math.sqrt(delta))/(2*a)
  print(f"Nghiem x1 = {no1:.2f}, x2 = {no2:.2f}")
