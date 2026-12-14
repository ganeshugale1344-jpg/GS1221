#==============================================================================
# QUESTION / PROGRAM 1: tic_tac_toe.py
#==============================================================================

def win(b,p):
 lines=[(0,1,2),(3,4,5),(6,7,8),(0,3,6),(1,4,7),(2,5,8),(0,4,8),(2,4,6)]
 return any(all(b[i]==p for i in line) for line in lines)
b=[" "]*9
for t in range(9):
 for r in (0,3,6): print(" | ".join(b[r:r+3]))
 p="X" if t%2==0 else "O"
 while True:
  try: i=int(input(f"{p} position 1-9: "))-1
  except ValueError: continue
  if i in range(9) and b[i]==" ": break
  print("Invalid.")
 b[i]=p
 if win(b,p): print(p,"wins"); break
else: print("Draw")


#==============================================================================
# QUESTION / PROGRAM 2: tower_of_hanoi.py
#==============================================================================

def hanoi(n, source, auxiliary, destination):
    if n==1:
        print(f"Move disk 1 from {source} to {destination}"); return
    hanoi(n-1,source,destination,auxiliary)
    print(f"Move disk {n} from {source} to {destination}")
    hanoi(n-1,auxiliary,source,destination)
n=int(input("Number of disks: "))
if n>0: hanoi(n,"A","B","C")
else: print("Enter a positive number.")
