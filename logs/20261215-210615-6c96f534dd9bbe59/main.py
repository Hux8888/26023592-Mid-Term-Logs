def process_scores(data): 
   TB=0.0
   if len(data)>0:
    for i in range(0,len(data)):
     tuple=data[i]
     score=float(tuple[1])
     TB+=score
    TB=TB/len(data)
   return TB

def checkstuds(data):
  studs=[]
  totallist=[]
  TB=process_scores(data)
  if len(data)>0:
   for i in range(0,len(data)):
     tuple=data[i]
     name=tuple[0]
     score=float(tuple[1])
     if score>TB:
       studs.append(name)
  totallist.append(TB)
  totallist.append(studs)
  tuple(totallist)
  return totallist
  

data = eval(input())
print(checkstuds(data))