def sum_scores_by_course(records):
    # Add your code here
    return None

record={}
numofinputs=int(input())

for i in range(0,numofinputs()):
  tempinput, tempnum = input.split()
  record[tempinput]=int(tempnum)
  if tempinput in record:
    record[tempinput]+=int(tempnum)

for key in sorted(record.key()):
  print(f"{key} {record[key]}")
