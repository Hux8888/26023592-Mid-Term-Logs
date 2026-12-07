def sum_of_digits(n):
    # Add your code here
    total = 0
    for i in n:
      total+=int(i)
    return total

n = input()
print(sum_of_digits(n))