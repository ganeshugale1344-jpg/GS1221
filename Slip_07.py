#==============================================================================
# QUESTION / PROGRAM 1: simple_chatbot.py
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


#==============================================================================
# QUESTION / PROGRAM 2: tic_tac_toe_alpha_beta.py
#==============================================================================

# Human (X) versus computer (O), minimax with alpha-beta pruning.
def winner(b):
    lines = [(0,1,2),(3,4,5),(6,7,8),(0,3,6),(1,4,7),(2,5,8),(0,4,8),(2,4,6)]
    for a,c,d in lines:
        if b[a] == b[c] == b[d] and b[a] != " ":
            return b[a]
    return None

def minimax(b, maximizing, alpha, beta):
    w = winner(b)
    if w == "O": return 1
    if w == "X": return -1
    if " " not in b: return 0
    if maximizing:
        best = -2
        for i in range(9):
            if b[i] == " ":
                b[i] = "O"; best = max(best, minimax(b, False, alpha, beta)); b[i] = " "
                alpha = max(alpha, best)
                if beta <= alpha: break
        return best
    best = 2
    for i in range(9):
        if b[i] == " ":
            b[i] = "X"; best = min(best, minimax(b, True, alpha, beta)); b[i] = " "
            beta = min(beta, best)
            if beta <= alpha: break
    return best

def show(b):
    for i in range(0,9,3): print(" | ".join(b[i:i+3]))
    print()
b = [" "] * 9
while not winner(b) and " " in b:
    show(b)
    try: p = int(input("Your move (1-9): ")) - 1
    except ValueError: continue
    if p not in range(9) or b[p] != " ": print("Invalid move."); continue
    b[p] = "X"
    if winner(b) or " " not in b: break
    best, move = -2, None
    for i in range(9):
        if b[i] == " ":
            b[i] = "O"; score = minimax(b, False, -2, 2); b[i] = " "
            if score > best: best, move = score, i
    b[move] = "O"
show(b)
print("Result:", winner(b) or "Draw")
