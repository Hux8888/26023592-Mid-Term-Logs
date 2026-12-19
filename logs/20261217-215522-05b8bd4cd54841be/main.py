# Write your code here
data=input()
valids=0
majority=len(data)/2

for i in set(data):
  if data.count(i) > majority:
    valids+=1

print(valids)