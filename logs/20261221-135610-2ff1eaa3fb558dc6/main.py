def is_isomorphic(a, b):
    # Add your code here
  if len(a)!=len(b):
    return False
  else:
    for i in range(0,len(a)):
      for j in range(i,len(a)):
        if (a[i]==a[j])!=(b[i]==b[j]):
          return False
    return True

      
a, b = input().split()
print(is_isomorphic(a, b))