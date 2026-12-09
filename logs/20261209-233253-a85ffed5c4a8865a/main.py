numberofinputs=int(input())
diction={}
dataword=[]
datanum=[]

for i in range(0,numberofinputs):
  tempinput, tempnumber=input().split()
  dataword.append(tempinput)
  datanum.append(int(tempnumber))

k = int(input())

def checkdictionnums(diction, k):
  for i in diction:
    if i > k:
      return True
  return False

if checkdictionnums(datanum, k)==False:
  print("EMPTY")
else:
  for i in range(0,len(dataword)):
    if datanum[i]>k:
      diction[dataword[i]]=datanum[i]
  for key in sorted(diction.keys()):
    print(f"{key} {diction[key]}")