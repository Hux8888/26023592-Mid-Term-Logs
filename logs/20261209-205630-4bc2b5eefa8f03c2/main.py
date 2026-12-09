# Write your code here
S=input()

def Doixung(Text):
 score=0
 LowerText=Text.lower()
 ReverseText=LowerText[::-1]
 for i in range(0,len(Text)):
   if LowerText[i]==ReverseText[i]:
     score=score+1
 if score==len(Text):
   print("Yes")
 else:
   print("No")
   
Doixung(S)