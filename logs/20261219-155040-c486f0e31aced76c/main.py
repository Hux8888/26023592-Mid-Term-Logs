# Write your code here
sentence=input()
nums=[]
tempnum=0

for i in sentence:
  if i.isdigit():
    tempnum=tempnum*10+int(i)
  else:
    nums.append(tempnum)
    tempnum=0

print(nums)