#==============================================================================
# QUESTION / PROGRAM 1: astar.py
#==============================================================================

import heapq
graph={'A': {'B': 9, 'C': 4, 'D': 7}, 'B': {'A': 9, 'E': 11}, 'C': {'A': 4, 'E': 17, 'F': 12}, 'D': {'A': 7, 'F': 14}, 'E': {'B': 11, 'C': 17, 'G': 5}, 'F': {'C': 12, 'D': 14, 'G': 9}, 'G': {'E': 5, 'F': 9}}
heuristic={'A': 21, 'B': 14, 'C': 18, 'D': 18, 'E': 5, 'F': 8, 'G': 0}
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
print("A* path and cost:",astar('A','G'))


#==============================================================================
# QUESTION / PROGRAM 2: hill_climbing.py
#==============================================================================

def f(x): return -x*x+4*x
def climb(x=0.0,step=0.1):
    while True:
        y=max((x-step,x+step),key=f)
        if f(y)<=f(x): return x,f(x)
        x=y
x,v=climb(float(input("Starting x (blank=0): ") or 0))
print(f"Maximum near x={x:.2f}, f(x)={v:.4f}")
