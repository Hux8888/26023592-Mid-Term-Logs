# Write your code here
S=input()

def Doixung(Text):
 score=0
 ReverseText=Text[::-1]
 for i in range(0,len(Text)):
   if Text[i]==ReverseText[i]:
     score=score+1
 if score==len(Text):
   print("perfect")
 elif score==len(Text)-2:
   print("good")
 else:
   print("bad")
   
Doixung(S)
   