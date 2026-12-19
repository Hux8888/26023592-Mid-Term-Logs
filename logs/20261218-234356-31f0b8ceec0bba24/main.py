# Write your code here
stuff=input()
listthing=[]
for i in stuff:
  listthing.append(i)

if listthing.count('[') == listthing.count(']') and listthing.count('{') == listthing.count('}') and listthing.count('(') == listthing.count(')') and listthing.count('<') == listthing.count('>'):
  print("YES")
else:
  print("NO")
 