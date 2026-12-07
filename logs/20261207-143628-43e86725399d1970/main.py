def fib(n: int) -> int:
    # Add your code here
    a, b = 0, 1
    for i in range(1,n+1):
      a, b = b, a+b
    return a

n = int(input())
print(fib(n))