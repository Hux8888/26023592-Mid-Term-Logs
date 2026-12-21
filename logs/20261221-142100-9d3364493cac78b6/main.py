def classifyNumber(n):
 try:
  Sn=0
  if n<1:
    Sn=0
  else:
   for i in range(1,n):
    if n%i==0:
      Sn+=i

  if Sn==n:
    return "0"
  elif Sn<n:
    return "-1"
  elif Sn>n:
    return "1"
 except EOFError:
   Sn=0
   return "-1"

n = int(input())
print(classifyNumber(n))