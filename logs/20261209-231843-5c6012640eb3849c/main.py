record={}
numofinputs=int(input())

for i in range(0,numofinputs):
  tempinput, tempnum = input().split()
  if tempinput in record:
    record[tempinput]+=int(tempnum)
  else:
    record[tempinput]=int(tempnum)

for key in sorted(record.keys()):
  print(f"{key} {record[key]}")
