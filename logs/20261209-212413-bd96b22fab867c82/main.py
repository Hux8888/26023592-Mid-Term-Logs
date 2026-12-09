# Write your code here
word=input()
if 'b'<=word.lower()<='z':
 print(chr(ord(word.lower())-1))
else:
  print("None")