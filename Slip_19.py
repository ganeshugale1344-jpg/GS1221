#==============================================================================
# QUESTION / PROGRAM 1: astar.py
#==============================================================================

import heapq
graph={'A': {'B': 2, 'E': 3}, 'B': {'A': 2, 'C': 1, 'F': 9}, 'C': {'B': 1}, 'E': {'A': 3, 'D': 6}, 'D': {'E': 6, 'F': 1}, 'F': {'B': 9, 'D': 1}}
heuristic={'A': 11, 'B': 6, 'C': 99, 'D': 1, 'E': 7, 'F': 0}
def astar(start,goal):
 pq=[(heuristic[start],0,start,[start])]; best={start:0}
 while pq:
  _,g,n,path=heapq.heappop(pq)
  if n==goal: return path,g
  if g!=best[n]: continue
  for v,w in graph[n].items():
   ng=g+w
   if ng<best.get(v,float("inf")):
    best[v]=ng; heapq.heappush(pq,(ng+heuristic[v],ng,v,path+[v]))
 return None
print("A* path and cost:",astar('A','F'))


#==============================================================================
# QUESTION / PROGRAM 2: hangman.py
#==============================================================================

import random
word=random.choice(["python","search","intelligence","algorithm"])
shown=set(); misses=0
while misses<6 and not all(c in shown for c in word):
    print(" ".join(c if c in shown else "_" for c in word))
    c=input("Guess one letter: ").lower()
    if len(c)!=1 or not c.isalpha(): print("Enter one letter."); continue
    if c in shown: print("Already used."); continue
    shown.add(c)
    if c not in word: misses+=1; print("Wrong:",misses,"/ 6")
print("You won!" if all(c in shown for c in word) else "You lost. Word:",word)
