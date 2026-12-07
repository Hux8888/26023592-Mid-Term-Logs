def Max_Of_Two(a, b):
    max=a
    if b>a:
      max=b
    return max


a, b = map(int, input().split())
print(Max_Of_Two(a, b))