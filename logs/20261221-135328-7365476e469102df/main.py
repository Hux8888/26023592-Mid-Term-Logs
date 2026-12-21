# TODO: Nếu n chưa dương, tiếp tục đọc bằng input().
# TODO: Kiểm tra số dương đầu tiên có nguyên tố không; in True hoặc False.
n=int(input())
checked=False

while n<=0:
  n=int(input())

def prime(n):
 if n <= 1:
  return False
 else:
  for i in range(2,n):
    if n%i==0:
      return False
  return True

print(prime(n))