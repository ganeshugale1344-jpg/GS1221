#==============================================================================
# QUESTION / PROGRAM 1: cryptarithm_send_more_money.py
#==============================================================================

from itertools import permutations
letters="SENDMORY"
for p in permutations(range(10),8):
 d=dict(zip(letters,p))
 if d["S"]==0 or d["M"]==0: continue
 send=1000*d["S"]+100*d["E"]+10*d["N"]+d["D"]
 more=1000*d["M"]+100*d["O"]+10*d["R"]+d["E"]
 money=10000*d["M"]+1000*d["O"]+100*d["N"]+10*d["E"]+d["Y"]
 if send+more==money: print(send,"+",more,"=",money,d); break


#==============================================================================
# QUESTION / PROGRAM 2: tower_of_hanoi.py
#==============================================================================

def hanoi(n,a,b,c):
    if n==1: print(f"Move disk 1 from {a} to {c}"); return
    hanoi(n-1,a,c,b); print(f"Move disk {n} from {a} to {c}"); hanoi(n-1,b,a,c)
n=int(input("Number of disks: "))
if n>0: hanoi(n,"A","B","C")
