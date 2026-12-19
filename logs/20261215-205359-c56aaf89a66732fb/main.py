def process_scores(data): 
   for i in range(0,len(data)):
     tuple=data.[i]
     score=float(tuple[1])
  
    return score

data = eval(input())
print(data.[0])
print(process_scores(data))