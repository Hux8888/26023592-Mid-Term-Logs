def is_perfect_number(x):
    # Add your code here
    total=0
    if n<=0:
      return False
    else:
      for i in range(1,x):
        if x%i==0:
          total+=i
      if total==x:
        return True
      else:
        return False

x = int(input())
print(is_perfect_number(x))