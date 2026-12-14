#==============================================================================
# QUESTION / PROGRAM 1: n_queens.py
#==============================================================================

n=int(input("Enter N: ")); pos=[]; count=0
def solve(r=0):
 global count
 if r==n:
  count+=1
  print("Solution",count)
  for c in pos: print(" ".join("Q" if j==c else "." for j in range(n)))
  return
 for c in range(n):
  if all(c!=x and abs(c-x)!=r-i for i,x in enumerate(pos)):
   pos.append(c); solve(r+1); pos.pop()
solve(); print("Total solutions:",count)


#==============================================================================
# QUESTION / PROGRAM 2: sort_sentence.py
#==============================================================================

sentence=input("Enter a sentence: ")
words=sentence.split()
print("Alphabetical order:", " ".join(sorted(words,key=str.casefold)))
