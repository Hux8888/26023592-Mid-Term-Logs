# Write your code here
num, N=map(int,input().split())
Money=num*((1+0.7/100)**N)
print(int(Money))
