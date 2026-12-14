#==============================================================================
# QUESTION / PROGRAM 1: cryptarithm_go_to_out.py
#==============================================================================

from itertools import permutations
for p in permutations(range(10),4):
 d=dict(zip("GOTU",p))
 if d["G"] and d["O"]:
  go=10*d["G"]+d["O"]; to=10*d["T"]+d["O"]; out=100*d["O"]+10*d["U"]+d["T"]
  if go+to==out: print(go,"+",to,"=",out,d); break
else: print("No solution found.")


#==============================================================================
# QUESTION / PROGRAM 2: remove_punctuation.py
#==============================================================================

import string
s=input("Enter a string: ")
print("Without punctuation:", "".join(c for c in s if c not in string.punctuation))
