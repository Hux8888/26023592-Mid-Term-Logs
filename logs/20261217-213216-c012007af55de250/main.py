nums=list(map(int, input().split()))
temphaihoa=[]
maxlength=0

def checknearestdifference(num, list):
  for i in range(num, len(list)-1):
    if i==num-1 or i==num+1:
      return i

      
for i in range(0,len(nums)-1):
  for j in range(i,len(nums)-1):
   othernum=checknearestdifference(nums[j], nums)
   if nums[j] == nums[i] or nums[j] == othernum:    
     temphaihoa.append(nums[j])
   print(temphaihoa)
  if len(temphaihoa) > maxlength:
    maxlength=len(temphaihoa)
  temphaihoa.clear()

print(maxlength)
