#==============================================================================
# QUESTION / PROGRAM 1: iddfs.py
#==============================================================================

graph={'A': ['B', 'C'], 'B': ['D', 'E'], 'C': ['F', 'G'], 'D': ['H', 'I'], 'E': [], 'F': ['K'], 'G': [], 'H': [], 'I': [], 'K': []}
def dls(n,goal,limit,path):
 if n==goal: return path+[n]
 if limit==0: return None
 for v in graph.get(n,[]):
  if v not in path:
   r=dls(v,goal,limit-1,path+[n])
   if r: return r
 return None
for depth in range(20):
 result=dls('A','G',depth,[])
 if result: print("IDDFS path:", " -> ".join(result)); break


#==============================================================================
# QUESTION / PROGRAM 2: monkey_banana.py
#==============================================================================

# State-space solution for the classic monkey-and-banana problem.
# Locations: door, window, middle. Box can be at window or middle.
from collections import deque
start=("door","window",False,False) # monkey, box, on_box, has_banana
actions=("walk_to_box","push_box_to_middle","climb_box","grasp_banana")
def next_states(s):
    m,b,on,has=s
    if has: return []
    out=[]
    if on: out.append((m,b,False,has,"climb_down"))
    elif m!=b: out.append((b,b,False,has,"walk_to_box"))
    elif b!="middle": out.append(("middle","middle",False,has,"push_box_to_middle"))
    elif m=="middle": out.append((m,b,True,has,"climb_box"))
    if on and m=="middle": out.append((m,b,on,True,"grasp_banana"))
    return out
q=deque([(start,[]) ]); seen={start}
while q:
    s,path=q.popleft()
    if s[3]:
        print("Plan:", " -> ".join(path)); break
    for ns in next_states(s):
        state=ns[:4]
        if state not in seen:
            seen.add(state); q.append((state,path+[ns[4]]))
