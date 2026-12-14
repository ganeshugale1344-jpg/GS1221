#==============================================================================
# QUESTION / PROGRAM 1: college_chatbot.py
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
# QUESTION / PROGRAM 2: minimax.py
#==============================================================================

# Minimax on a binary tree of eight leaf utilities.
def minimax(values, maximizing=True):
 if len(values)==1: return values[0]
 mid=len(values)//2
 a=minimax(values[:mid],not maximizing); b=minimax(values[mid:],not maximizing)
 return max(a,b) if maximizing else min(a,b)
values=[3,5,2,9,12,5,23,23]
print("Leaf values:",values); print("Optimal minimax value:",minimax(values))
