#==============================================================================
# QUESTION / PROGRAM 1: count_case.py
#==============================================================================

s = input("Enter a string: ")
upper = sum(ch.isupper() for ch in s)
lower = sum(ch.islower() for ch in s)
print("Uppercase:", upper)
print("Lowercase:", lower)


#==============================================================================
# QUESTION / PROGRAM 2: tic_tac_toe.py
#==============================================================================

def winner(b,p):
    lines=[(0,1,2),(3,4,5),(6,7,8),(0,3,6),(1,4,7),(2,5,8),(0,4,8),(2,4,6)]
    return any(all(b[i]==p for i in line) for line in lines)
b=[" "]*9
for turn in range(9):
    for r in range(0,9,3): print(" | ".join(b[r:r+3]))
    p="X" if turn%2==0 else "O"
    while True:
        try: i=int(input(f"{p}, choose 1-9: "))-1
        except ValueError: continue
        if 0<=i<9 and b[i]==" ": break
        print("Invalid move.")
    b[i]=p
    if winner(b,p):
        print(p,"wins!"); break
else: print("Draw!")
