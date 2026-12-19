# Write your code here

sentence=input()
sentencelist=[]
nums=[]

tempnum=0
# em không biết vì sao test 2 ko có 12 và test 3 ko có 234
for i in range(0,len(sentence)):
  print(sentence[i])
  if not sentence[i].isdigit():
    if tempnum!=0:
      nums.append(tempnum)
    elif sentence[i-1]=="0":
      nums.append(0)
    tempnum=0
  else:
    tempnum=tempnum*10+int(sentence[i])

tong=sum(nums)
TB=tong/len(nums)

if TB.is_integer():
 print(tong, int(TB))
else:
 print(tong, f"{TB:.2f}")