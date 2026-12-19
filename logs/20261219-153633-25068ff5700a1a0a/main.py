# Write your code here
sentence=input()
nums=[]
tempnum=0

for i in range(0,len(sentence)):
  if not i == len(sentence) and sentence[i].isdigit() and sentence[i+1].isdigit():
    tempnum=tempnum*10+int(sentence[i])
  elif not i == len(sentence) and sentence[i].isdigit() and not sentence[i+1].isdigit():
    tempnum=tempnum+int(sentence[i])
  elif i == len(sentence) and sentence[i].isdigit():
    tempnum=tempnum+int(sentence[i])
  else:
    nums.append(tempnum)
    tempnum=0

print(nums)