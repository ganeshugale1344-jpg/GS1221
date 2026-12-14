#==============================================================================
# QUESTION / PROGRAM 1: dfs.py
#==============================================================================

graph={1: [2, 3, 4], 2: [1, 4, 5], 3: [1, 4], 4: [1, 2, 3, 7], 5: [2, 6, 7], 6: [5, 7], 7: [4, 5, 6]}
def search(start,goal):
    visited=set(); path=[]
    def visit(n):
        visited.add(n); path.append(n)
        if n==goal: return True
        for v in graph.get(n,[]):
            if v not in visited and visit(v): return True
        path.pop(); return False
    return path if visit(start) else None
result=search(2,7)
print("DFS path:",result)


#==============================================================================
# QUESTION / PROGRAM 2: remove_punctuation.py
#==============================================================================

import string
text = input("Enter a string: ")
cleaned = "".join(ch for ch in text if ch not in string.punctuation)
print("String without punctuation:", cleaned)
