def process_scores(data): 
   TB=0
   for i in range(0,len(data)):
     tuple=data[i]
     score=float(tuple[1])
     TB+=score
    TB=TB/len(data)
    return TB

data = eval(input())
print(data.[0])
print(process_scores(data))