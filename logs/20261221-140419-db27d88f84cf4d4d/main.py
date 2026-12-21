import math
print(math.sqrt(4))
a = int(input())
b = int(input())
c = int(input())

delta=b**2-(4*a*c)
nokep=b/(2*a)
no1=(b-math.sqrt(delta))/(2*a)
no2=(b-math.sqrt(delta))/(2*a)

if a==b==c==0:
  print("Vo so nghiem")
elif delta < 0:
  print("Vo nghiem")
elif delta==0:
  print(f"Nghiem x ={nokep:.2f}")
elif delta>0:
  print(f"Nghiem x1 = {no1:.2f}, x2 = {no2:.2f}")
