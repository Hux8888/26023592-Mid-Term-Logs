# Write your code here
a, b = map(int, input().split())
total=a*b
while total>10:
  total+total%10
print(total)