# Write your code here
line=input()
temp=[]

for i in line:
  if i in "([{<":
    temp.append(i)
  elif i == ")" and temp and temp[-1] == "(":
    temp.pop()
  elif i == "]" and temp and temp[-1] == "[":
    temp.pop()
  elif i == "}" and temp and temp[-1] == "{":
    temp.pop()
  elif i == ">" and temp and temp[-1] == "<":
    temp.pop()
  print(temp)
  else:
    print(temp)
    print("NO")
    break
else:
  if not temp:
    print("YES")
  else:
    print("NO")