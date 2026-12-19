# Write your code here
data=list(map(int, input().strip("[]").split(",")))
valids=0
majority=len(data)/2

for i in set(data):
  if data.count(i) > majority:
    valids+=1

if valids==0:
  valids="not found"
  
print(valids)