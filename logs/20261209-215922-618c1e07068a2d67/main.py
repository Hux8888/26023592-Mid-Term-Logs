listofnums = list(map(int, input().split()))

def CheckTang(list):
  for i in range(1,len(list)):
   if not list[i-1] < list[i]:
     return False
  return True

def CheckGiam(list):
  for i in range(0,len(list)-1):
   if not list[i] > list[i+1]:
     return False
  return True
  
if CheckTang(listofnums) == True:
  print("Tang")
elif CheckGiam(listofnums) == True:
  print("Giam")
else:
  print("Vo danh")
  