# Write your code here
sentence=input()
nums=[]
tempnum=0

for i in sentence:
  if not "0" <= i <= "9":
    nums.append(tempnum)
    tempnum=0
  else:
    tempnum=tempnum*10+int(i)

print(nums)