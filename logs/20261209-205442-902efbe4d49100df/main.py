# TODO: Với mỗi x từ 1 đến n, tính số phần tử của dãy Collatz tới 1.
# TODO: Chọn độ dài lớn nhất; nếu hòa, lấy x nhỏ nhất.
# TODO: In x và L, cách nhau một dấu cách.
n=int(input())
longest_x=0
max_loop=0
for num in range (1,n+1):
  currentnum=num
  loop=1
  while currentnum>1:
    if currentnum%2==0:
      currentnum=currentnum//2
    else:
      currentnum=currentnum*3 + 1
    loop=loop+1
  if loop>max_loop:
    longest_x=num
    max_loop=loop
print(f"{longest_x} {max_loop}")
      