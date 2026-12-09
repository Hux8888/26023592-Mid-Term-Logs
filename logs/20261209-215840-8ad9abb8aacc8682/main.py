list1 = list(map(int, input().split()))
try:
 list2 = list(map(int, input().split()))
except EOFError:
 list2=[]
list3 = []

for num in list1:
  if num in list2 and num not in list3:
    list3.append(num)

print(list3)