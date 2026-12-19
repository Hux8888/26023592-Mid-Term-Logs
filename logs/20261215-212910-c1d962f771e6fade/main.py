def process_scores(data): 
   TB=0.0
   if len(data)>0:
    for i in range(0,len(data)):
     tuplething=data[i]
     score=float(tuplething[1])
     TB+=score
    TB= round(TB/len(data), 2)
   return TB

def checkstuds(data):
  studs=[]
  totallist=[]
  TB=process_scores(data)
  if len(data)>0:
   for i in range(0,len(data)):
     tuplething=data[i]
     name=tuplething[0]
     score=float(tuplething[1])
     if score>=TB:
       studs.append(name)
  studs.sort()
  totallist.append(TB)
  totallist.append(studs) 
  return tuple(totallist)
  

data = eval(input())
print(str(checkstuds(data).replace("'",'"'))))