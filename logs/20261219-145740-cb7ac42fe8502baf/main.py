# Write your code here
line=input()
temp=[]

for i in line:
  if i in "([{<":
    temp.append(i)
  elif i == ")" and temp and line[-1] == "(":
    line.pop()
  elif i == "]" and temp and line[-1] == "[":
    line.pop()
  elif i == "}" and temp and line[-1] == "{":
    line.pop()
  elif i == ">" and temp and line[-1] == "<":
    line.pop()
  else:
    print("NO")
    break
else:
  if line:
    print("YES")
  else:
    print("NO")