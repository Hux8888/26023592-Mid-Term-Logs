def process_scores(data): 
   TB=0.0
   if data not == []:
    for i in range(0,len(data)):
     tuple=data[i]
     score=float(tuple[1])
     TB+=score
    TB=TB/len(data)
   return TB

data = eval(input())
print(process_scores(data))