# Write your code here
n1, n2 = map(int,input().split())
total = 0
def Prime(number):
  Is_prime=True
  if number==1:
    Is_prime=False
  for i in range(2,number):
    if number%i==0:
      Is_prime=False
  return Is_prime
  
for num in range(n1,n2+1):
    if Prime(num)==True:
      total+=num
print(total)
  