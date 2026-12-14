#==============================================================================
# QUESTION / PROGRAM 1: calendar.py
#==============================================================================

import calendar
month = int(input("Enter month (1-12): "))
year = int(input("Enter year: "))
if 1 <= month <= 12:
    print(calendar.month(year, month))
else:
    print("Invalid month.")


#==============================================================================
# QUESTION / PROGRAM 2: dfs.py
#==============================================================================

graph={1: [3, 2], 3: [2], 2: [4], 4: [5, 6], 5: [3, 7], 6: [], 7: [6]}
def search(start,goal):
    visited=set(); path=[]
    def visit(n):
        visited.add(n); path.append(n)
        if n==goal: return True
        for v in graph.get(n,[]):
            if v not in visited and visit(v): return True
        path.pop(); return False
    return path if visit(start) else None
result=search(1,7)
print("DFS path:",result)
