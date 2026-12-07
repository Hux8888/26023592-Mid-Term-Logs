def is_prime_number(x):
    if x<=1:
      return False
    else:
      for i in range(1,x):
        if x%i==0:
          return False
    return True

x = int(input())
print(is_prime_number(x))