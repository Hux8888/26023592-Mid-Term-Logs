def classifyNumber(n):
  Sn=0
  for i in range(1,n):
    if n%i==0:
      Sn+=i

  if Sn==n:
    return "0"
  elif Sn<n:
    return "-1"
  elif Sn>n:
    return "1"
  

n = int(input())
print(classifyNumber(n))