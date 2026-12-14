#==============================================================================
# QUESTION / PROGRAM 1: means_ends_analysis.py
#==============================================================================

# Means-ends analysis: repeatedly reduce the difference between two strings
# using insertion, deletion, and substitution.
def transform(start, goal):
    s=list(start); steps=[]
    i=0
    while i < min(len(s),len(goal)):
        if s[i] != goal[i]:
            old=s[i]; s[i]=goal[i]
            steps.append(f"Replace position {i}: {old} -> {goal[i]} | {''.join(s)}")
        i+=1
    while len(s)>len(goal):
        removed=s.pop()
        steps.append(f"Delete {removed} | {''.join(s)}")
    while len(s)<len(goal):
        ch=goal[len(s)]; s.append(ch)
        steps.append(f"Append {ch} | {''.join(s)}")
    return steps
a=input("Enter source lowercase string: ")
b=input("Enter target lowercase string: ")
for step in transform(a,b): print(step)
print("Final:",b)


#==============================================================================
# QUESTION / PROGRAM 2: water_jug_4_3.py
#==============================================================================

from collections import deque
q=deque([((0,0),[(0,0)])]); seen={(0,0)}
while q:
 (a,b),path=q.popleft()
 if b==2: print("Solution states:",path); break
 x=min(a,3-b); y=min(b,4-a)
 for s in [(4,b),(a,3),(0,b),(a,0),(a-x,b+x),(a+y,b-y)]:
  if s not in seen: seen.add(s); q.append((s,path+[s]))
