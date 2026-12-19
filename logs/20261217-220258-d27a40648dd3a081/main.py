# Write your code here
data=eval(input())
print(data)
valids=0
majority=len(data)/2

for i in set(data):
  if data.count(i) > majority:
    valids=i

if valids==0:
  valids="not found"
  
print(valids)