#==============================================================================
# QUESTION / PROGRAM 1: eight_queens.py
#==============================================================================

n=8; pos=[]; count=0
def solve(r=0):
 global count
 if r==n:
  count+=1
  if count==1:
   for c in pos: print(" ".join("Q" if j==c else "." for j in range(n)))
  return
 for c in range(n):
  if all(c!=x and abs(c-x)!=r-i for i,x in enumerate(pos)):
   pos.append(c); solve(r+1); pos.pop()
solve(); print("Total solutions:",count)


#==============================================================================
# QUESTION / PROGRAM 2: minimax.py
#==============================================================================

# Minimax for a small binary game tree; edit leaf scores as needed.
def minimax(depth, node, maximizing, values, max_depth):
    if depth == max_depth: return values[node]
    left=minimax(depth+1,node*2,False,values,max_depth)
    right=minimax(depth+1,node*2+1,False,values,max_depth)
    return max(left,right) if maximizing else min(left,right)
values=[3,5,2,9,12,5,23,23]
print("Optimal value:", minimax(0,0,True,values,3))
