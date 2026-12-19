# Write your code here
sentence=input()
nums=[]
tempnum=0

for i in range(0,len(sentence)):
  if not sentence[i].isdigit():
    nums.append(tempnum)
    tempnum=0
  else:
    tempnum=tempnum*10+int(sentence[i])

print(nums)