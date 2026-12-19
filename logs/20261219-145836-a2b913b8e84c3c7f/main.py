# Write your code here
line=input()
temp=[]

for i in line:
  if i in "([{<":
    temp.append(i)
  elif i == ")" and temp and line[-1] == "(":
    temp.pop()
  elif i == "]" and temp and line[-1] == "[":
    temp.pop()
  elif i == "}" and temp and line[-1] == "{":
    temp.pop()
  elif i == ">" and temp and line[-1] == "<":
    temp.pop()
  else:
    print("NO")
    break
else:
  if not line:
    print("YES")
  else:
    print("NO")