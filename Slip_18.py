#==============================================================================
# QUESTION / PROGRAM 1: remove_stopwords_file_nltk.py
#==============================================================================

# pip install nltk; first run downloads stopwords corpus.
import nltk
from nltk.corpus import stopwords
from nltk.tokenize import wordpunct_tokenize
try: nltk.data.find("corpora/stopwords")
except LookupError: nltk.download("stopwords")
filename=input("Text file (default input.txt): ") or "input.txt"
with open(filename,encoding="utf-8") as f: content=f.read()
filtered=[w for w in wordpunct_tokenize(content) if w.lower() not in set(stopwords.words("english"))]
print(" ".join(filtered))


#==============================================================================
# QUESTION / PROGRAM 2: room_object_arrangement_astar.py
#==============================================================================

# Assumptions: room 10x8; five 2x1 rectangles and four 1x1 squares.
# A* places non-overlapping objects in row-major order. Cost=objects placed;
# heuristic=objects remaining. A placement is a legal successor state.
import heapq
W,H=10,8; objects=[(2,1)]*5+[(1,1)]*4
start=(0,0); pq=[(len(objects),0,start,[])]; best={start:0}
while pq:
 _,g,(i,mask),path=heapq.heappop(pq)
 if i==len(objects):
  print("Placements (object,type,x,y,w,h):"); print(*path,sep="\\n"); break
 w,h=objects[i]
 for y in range(H-h+1):
  for x in range(W-w+1):
   bits=sum(1<<((y+dy)*W+x+dx) for dy in range(h) for dx in range(w))
   if mask&bits: continue
   state=(i+1,mask|bits); ng=g+1
   if ng<best.get(state,10**9):
    best[state]=ng
    heapq.heappush(pq,(ng+len(objects)-i-1,ng,state,path+[(i+1,"rectangle" if w>1 else "square",x,y,w,h)]))
