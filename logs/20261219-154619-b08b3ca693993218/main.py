# Write your code here
sentence=input()
nums=[]
tempnum=0
hasnum=False

for i in range(0,len(sentence)):
  if sentence[i].isdigit():
    tempnum=tempnum*10+int(sentence[i])
    hasnum==True
  elif hasnum==True:
    nums.append(tempnum)
    tempnum=0
    hasnum==False

print(nums)