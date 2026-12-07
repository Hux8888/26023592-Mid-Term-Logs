def uses_only(word, letter):
    # Add your code here
  lowerword = word.lower()
  lowerletter = letter.lower()
  for ch in lowerword:
    if ch not in lowerletter:
      return False
  return True

def uses_all(word, letter):
    # Add your code here
  lowerword = word.lower()
  lowerletter = letter.lower()
  for ch in lowerletter:
    if ch not in lowerword:
      return False
  return True

word = input()
letters = input()
print(uses_only(word, letters))
print(uses_all(word, letters))