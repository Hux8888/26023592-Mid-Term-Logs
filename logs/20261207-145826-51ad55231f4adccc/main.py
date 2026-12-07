def hamming_distance(x, y):
    # Add your code here
    stringbit1=""
    stringbit2=""
    dist=0

    while x>0:
      stringbit1= str(x%2) + stringbit1
      x=x//2

    while y>0:
      stringbit2= str(y%2) + stringbit2
      y=y//2

    while len(stringbit1)!=len(stringbit2):
      if len(stringbit1) < len(stringbit2):
        stringbit1 = "0" + stringbit1
      else:
        stringbit2 = "0" + stringbit2
    
    for i in range(0,len(stringbit1)):
      if stringbit1[i] != stringbit2[i]:
        dist+=1

    return dist
x, y = map(int, input().split())
print(hamming_distance(x, y))