#==============================================================================
# QUESTION / PROGRAM 1: calendar.py
#==============================================================================

import calendar
month=int(input("Enter month (1-12): ")); year=int(input("Enter year: "))
print(calendar.month(year,month) if 1<=month<=12 else "Invalid month")


#==============================================================================
# QUESTION / PROGRAM 2: four_queens.py
#==============================================================================

n=4; pos=[]
def solve(r=0):
 if r==n:
  for c in pos: print(" ".join("Q" if j==c else "." for j in range(n)))
  return True
 for c in range(n):
  if all(c!=x and abs(c-x)!=r-i for i,x in enumerate(pos)):
   pos.append(c)
   if solve(r+1): return True
   pos.pop()
 return False
solve()
