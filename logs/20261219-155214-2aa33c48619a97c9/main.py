# Write your code here
sentence=input()
nums=[]
tempnum=0

for i in sentence:
  if not i.isdigit():
    nums.append(tempnum)
    tempnum=0
  else:
    tempnum=tempnum*10+int(i)

print(nums)