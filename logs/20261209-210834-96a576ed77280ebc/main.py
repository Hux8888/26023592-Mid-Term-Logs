# Write your code here
x0, y0= map(float, input().split())
R=float(input())
x1, y1= map(float, input().split())

maththing=(x1-x0)**2 + (y1-y0)**2
if maththing < R**2:
  print(f"A({x1}, {y1}) nam trong duong tron")
elif maththing == R**2:
  print(f"A({x1}, {y1}) nam tren duong tron"):
else:
  print(f"A({x1}, {y1}) nam ngoai duong tron")