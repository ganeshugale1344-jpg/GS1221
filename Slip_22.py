#==============================================================================
# QUESTION / PROGRAM 1: alpha_beta_pruning.py
#==============================================================================

# Example game tree: root MAX, then MIN, then leaf utilities.
def alphabeta(node, depth, alpha, beta, maximizing, tree):
    if depth==0 or isinstance(tree[node],int): return tree[node]
    if maximizing:
        value=float("-inf")
        for child in tree[node]:
            value=max(value,alphabeta(child,depth-1,alpha,beta,False,tree))
            alpha=max(alpha,value)
            if alpha>=beta: break
        return value
    value=float("inf")
    for child in tree[node]:
        value=min(value,alphabeta(child,depth-1,alpha,beta,True,tree))
        beta=min(beta,value)
        if alpha>=beta: break
    return value
tree={"A":["B","C"],"B":["D","E"],"C":["F","G"],"D":3,"E":5,"F":2,"G":9}
print("Optimal value:",alphabeta("A",2,float("-inf"),float("inf"),True,tree))


#==============================================================================
# QUESTION / PROGRAM 2: simple_chatbot.py
#==============================================================================

# Replace sample details with your own college information.
knowledge={
 "name":"I am a student assistant chatbot.",
 "college":"Your college name is not configured yet.",
 "course":"I can provide course and department information.",
 "timing":"Please configure the college working hours.",
 "library":"Please configure library hours and rules.",
 "fees":"Please contact the college office for current fee details.",
 "principal":"Please configure the principal's name."
}
print("College Bot: ask about name, college, course, timing, library, fees, principal. Type bye to exit.")
while True:
    q=input("You: ").lower().strip()
    if q in ("bye","exit","quit"): print("Bot: Goodbye!"); break
    answer=next((v for k,v in knowledge.items() if k in q), "I don't have that information. Please ask the college office.")
    print("Bot:",answer)
