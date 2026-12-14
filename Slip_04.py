#==============================================================================
# QUESTION / PROGRAM 1: bfs.py
#==============================================================================

from collections import deque
graph={1: [2, 3], 2: [1, 4, 5], 3: [1, 6, 7], 4: [2, 8], 5: [2, 8], 6: [3, 8], 7: [3, 8], 8: [4, 5, 6, 7]}
def bfs(start,goal):
 q=deque([(start,[start])]); seen={start}
 while q:
  n,path=q.popleft()
  if n==goal: return path
  for v in graph.get(n,[]):
   if v not in seen: seen.add(v); q.append((v,path+[v]))
 return None
print("BFS path:",bfs(1,8))


#==============================================================================
# QUESTION / PROGRAM 2: hangman.py
#==============================================================================

import random
words = ["python", "computer", "algorithm", "college", "artificial"]
word = random.choice(words)
guessed, wrong, limit = set(), 0, 6
while wrong < limit:
    print("Word:", " ".join(c if c in guessed else "_" for c in word))
    if all(c in guessed for c in word):
        print("You won!"); break
    ch = input("Guess one alphabet: ").lower()
    if len(ch) != 1 or not ch.isalpha():
        print("Enter exactly one alphabet."); continue
    if ch in guessed:
        print("Already guessed."); continue
    guessed.add(ch)
    if ch not in word:
        wrong += 1
        print(f"Wrong guesses: {wrong}/{limit}")
else:
    print("You lost. Word was:", word)
