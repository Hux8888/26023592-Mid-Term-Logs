total = 0
def use_all(word, wordsallowed):
  for ch in wordsallowed.lower():
    if not ch in word.lower():
      return False
  return True

def use_only(word, wordsallowed):
  for ch in word.lower():
    if not ch in wordsallowed.lower():
      return False
  return True

def check_word(word, wordsallowed, requiredword):
  if len(word)<4 or requiredword.lower() not in word.lower() or use_only(word, wordsallowed)==False:
    return False
  else:
    return True

def scoring(word, wordsallowed, requiredword):
  score = 0 
  if check_word(word, wordsallowed, requiredword)==False:
    return score

  if len(word)==4:
    score+=1
  else:
    score+=len(word)

  if use_all(word, wordsallowed)==True:
    score+=7
    
  global total
  total+=score

  return score

allowedwords=input()
required=input()
numofinputs=int(input())

for i in range(0,numofinputs):
  word=input()
  print(f"{word} {scoring(word, allowedwords, required)}")
print(f"Total: {total}")  