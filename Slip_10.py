#==============================================================================
# QUESTION / PROGRAM 1: cryptarithm_two_two_four.py
#==============================================================================

from itertools import permutations
letters = "TWOFUR"
for p in permutations(range(10), len(letters)):
    d=dict(zip(letters,p))
    if d["T"]==0 or d["F"]==0: continue
    two=100*d["T"]+10*d["W"]+d["O"]
    four=1000*d["F"]+100*d["O"]+10*d["U"]+d["R"]
    if two+two==four:
        print(f"{two} + {two} = {four}", d); break
else: print("No solution found.")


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
