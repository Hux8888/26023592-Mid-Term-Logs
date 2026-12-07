def is_isomorphic(a, b):
    # Add your code here
    if len(a)!=len(b):
      return False
    for i in range(0,len(a)):
      for j in range(0,i):
        if (a[i]==a[j]) != (b[i]==b[j]):
          return False
    return True

a, b = input().split()
print(is_isomorphic(a, b))