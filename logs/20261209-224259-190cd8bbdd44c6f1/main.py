# Write your code here
name=input()
birth=input()
currentyear=int(input())

birthyear=birth.split("-")[2]
age=currentyear-birthyear

if age<0:
  print(f"Calculated age is negative ({age})!")
else:
  dict={"name": name, "age": age}
  print(dict)