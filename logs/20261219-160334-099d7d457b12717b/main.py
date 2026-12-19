# Write your code here

sentence=input()
sentencelist=[]
nums=[]

tempnum=0

for i in range(0,len(sentence)):
  if not sentence[i].isdigit():
    if tempnum!=0:
      nums.append(tempnum)
    elif sentence[i-1]=="0":
      nums.append(0)
    tempnum=0
  else:
    tempnum=tempnum*10+int(sentence[i])

tong=0
TB=0

for i in nums:
  tong+=i

TB=tong/len(nums):

print(tong, TB)