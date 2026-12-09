# Write your code here
numberofinputs=int(input())
data=[]
diction = {}
dataword=[]
datanum=[]

for i in range(1,numberofinputs+1):
  tempinput, tempnumber=input().split()
  dataword.append(tempinput)
  datanum.append(int(tempnumber))

  
k = int(input())

for i in range(0,len(dataword)):
  if datanum[i] > k:
    diction[dataword[i]] = datanum[i]
    print(diction[dataword[i]])