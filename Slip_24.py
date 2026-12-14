#==============================================================================
# QUESTION / PROGRAM 1: cryptarithm_cross_roads_danger.py
#==============================================================================

# CROSS + ROADS = DANGER. Distinct letters receive distinct digits.
from itertools import permutations
letters="CROSDANGE"
for p in permutations(range(10),len(letters)):
 d=dict(zip(letters,p))
 if d["C"]==0 or d["R"]==0 or d["D"]==0: continue
 cross=10000*d["C"]+1000*d["R"]+100*d["O"]+11*d["S"]
 roads=10000*d["R"]+1000*d["O"]+100*d["A"]+10*d["D"]+d["S"]
 danger=100000*d["D"]+10000*d["A"]+1000*d["N"]+100*d["G"]+10*d["E"]+d["R"]
 if cross+roads==danger: print(cross,"+",roads,"=",danger,d); break
else: print("No solution found.")


#==============================================================================
# QUESTION / PROGRAM 2: sort_sentence.py
#==============================================================================

s=input("Enter a sentence: ")
print(" ".join(sorted(s.split(),key=str.casefold)))
