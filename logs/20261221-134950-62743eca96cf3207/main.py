# TODO: Nếu n chưa dương, tiếp tục đọc bằng input().
# TODO: Kiểm tra số dương đầu tiên có nguyên tố không; in True hoặc False.
n=int(input())
checked=False

while n<0:
  n=int(input())

if n <= 1:
  print("False")
else:
  for i in range(2,n+1):
    if n%i==0:
      print("False")
      checked=True

  if checked==False:
    print("True")
    checked=True