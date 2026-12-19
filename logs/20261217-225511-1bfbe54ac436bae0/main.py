# Write your code here
N, T=map(int, input().split())
daynumber=N
daysinmonth=[31, 29, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]

if T>12 or T<1:
  print("invalid")
else:
  if T>1:
   for month in range(0, T-2):
     daysinmonth+=daysinmonth[month]
     
  print(daynumber)