nums=list(map(int, input().split()))
temphaihoa=[]
maxlength=0

for i in range(0,len(nums)-1):
  #checked=False
  for j in range(i,len(nums)-1):
   minnum=0
   maxnum=0
   #if checked==False:
     #if nums[j] == nums[i] or nums[j] == nums[i]-1:
    
   if nums[j] == nums[i] or nums[j] == nums[i]-1 or nums[j] == nums[i]+1:
     temphaihoa.append(nums[j])
  if len(temphaihoa) > maxlength:
    maxlength=len(temphaihoa)
  temphaihoa.clear()

print(maxlength)
