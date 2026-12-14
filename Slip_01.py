#==============================================================================
# QUESTION / PROGRAM 1: dfs.py
#==============================================================================

graph={1: [2, 3], 2: [1, 4, 5], 3: [1, 6, 7], 4: [2, 8], 5: [2, 8], 6: [3, 8], 7: [3, 8], 8: [4, 5, 6, 7]}
def search(start,goal):
    visited=set(); path=[]
    def visit(n):
        visited.add(n); path.append(n)
        if n==goal: return True
        for v in graph.get(n,[]):
            if v not in visited and visit(v): return True
        path.pop(); return False
    return path if visit(start) else None
result=search(1,8)
print("DFS path:",result)


#==============================================================================
# QUESTION / PROGRAM 2: hill_climbing.py
#==============================================================================

def f(x):
    return -x*x + 4*x

def hill_climb(start=0.0, step=0.1, max_steps=1000):
    x = start
    for _ in range(max_steps):
        candidates = [x-step, x+step]
        best = max(candidates, key=f)
        if f(best) <= f(x):
            break
        x = best
    return x, f(x)

if __name__ == "__main__":
    start = float(input("Enter starting x (default 0): ") or 0)
    x, value = hill_climb(start)
    print(f"Maximum near x = {x:.2f}; f(x) = {value:.4f}")
