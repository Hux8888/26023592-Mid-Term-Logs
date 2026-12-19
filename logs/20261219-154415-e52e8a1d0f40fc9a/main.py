# Write your code here
sentence=input()
nums=[]
tempnum=0

for i in range(0,len(sentence)):
  if sentence[i].isdigit():
    tempnum=tempnum*10+int(sentence[i])
  else:
    nums.append(tempnum)
    delay(0.01)
    tempnum=0

print(nums)