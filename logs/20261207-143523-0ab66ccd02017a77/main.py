def index_of_k(arr, k):
    # Add your code here
    spot=1
    if k in arr:
      for i in range(0,len(arr)):
        if arr[i]==k:
          spot+=i
          return spot
    else:
      return -1

if __name__ ==  "__main__":
    arr = list(map(int, input().split()))
    k = int(input())
    print (index_of_k(arr, k))