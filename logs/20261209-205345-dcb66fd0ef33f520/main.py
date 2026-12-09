# Write your code here
n=int(input())
digit=0

for i in range(1,n+1):
  if n%i==0 and i%2==0:
    digit=digit+1
      
print(digit)
  