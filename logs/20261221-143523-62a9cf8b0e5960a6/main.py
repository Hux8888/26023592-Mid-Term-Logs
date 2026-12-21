n, k=map(int, input().split())


def checkstep(n, k):
  if k < 0:
    return "NO"
  elif k==0 and n==0:
    return "YES"
  elif k==0 and n!=0:
    return "NO"
  else:
   for i in range(0,k+1):
    if 2*(i) - 1*(k-i) == n:
      return "YES"
   return "NO"

print(checkstep(n, k))