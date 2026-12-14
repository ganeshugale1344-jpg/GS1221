#==============================================================================
# QUESTION / PROGRAM 1: college_chatbot.py
#==============================================================================

# Customize the dictionary with your own college details.
answers={"college":"Please set your college name in this program.",
"course":"M.Sc. Computer Science, Semester I (sample response).",
"department":"Please set your department details.",
"library":"Please set library timings.",
"fees":"Contact the college office for fee details."}
print("College information bot. Ask a question; type exit to stop.")
while True:
 q=input("You: ").lower()
 if q in ("exit","bye"): break
 print("Bot:",next((v for k,v in answers.items() if k in q),"Sorry, I do not know that."))


#==============================================================================
# QUESTION / PROGRAM 2: eight_puzzle_astar.py
#==============================================================================

import heapq
START = (1,2,3,4,0,6,7,5,8)  # 0 represents the blank
GOAL  = (1,2,3,4,5,6,7,8,0)
def h(state):
    return sum(abs(i//3-vpos//3)+abs(i%3-vpos%3)
               for i,x in enumerate(state) if x
               for vpos in [GOAL.index(x)])
def neighbors(s):
    z=s.index(0); r,c=divmod(z,3)
    for dr,dc in ((-1,0),(1,0),(0,-1),(0,1)):
        nr,nc=r+dr,c+dc
        if 0<=nr<3 and 0<=nc<3:
            j=nr*3+nc; a=list(s); a[z],a[j]=a[j],a[z]
            yield tuple(a)
def astar(start):
    pq=[(h(start),0,start,[])]
    best={start:0}
    while pq:
        _,g,s,path=heapq.heappop(pq)
        if s==GOAL: return path+[s]
        if g!=best[s]: continue
        for n in neighbors(s):
            ng=g+1
            if ng<best.get(n,10**9):
                best[n]=ng; heapq.heappush(pq,(ng+h(n),ng,n,path+[s]))
    return None
if __name__=="__main__":
    raw=input("Enter 9 numbers (0 for blank), space-separated; blank for sample: ").strip()
    start=tuple(map(int,raw.split())) if raw else START
    if len(start)!=9 or set(start)!=set(range(9)): raise ValueError("Need 0..8 exactly once.")
    result=astar(start)
    if result:
        print("Moves:",len(result)-1)
        for s in result:
            for i in range(0,9,3): print(s[i:i+3])
            print()
    else: print("No solution.")
