#==============================================================================
# QUESTION / PROGRAM 1: bfs.py
#==============================================================================

from collections import deque
graph={1: [2, 4], 2: [1, 3], 3: [2, 4, 5, 6], 4: [1, 3, 2], 5: [3, 7, 8], 6: [3, 8], 7: [5, 8], 8: [5, 6, 7]}
def bfs(start,goal):
 q=deque([(start,[start])]); seen={start}
 while q:
  n,path=q.popleft()
  if n==goal: return path
  for v in graph.get(n,[]):
   if v not in seen: seen.add(v); q.append((v,path+[v]))
 return None
print("BFS path:",bfs(1,8))


#==============================================================================
# QUESTION / PROGRAM 2: lemmatization_nltk.py
#==============================================================================

# First run: pip install nltk
# NLTK may download WordNet data on the first run.
import nltk
from nltk.stem import WordNetLemmatizer
for resource, package in [("corpora/wordnet", "wordnet"), ("corpora/omw-1.4", "omw-1.4")]:
    try:
        nltk.data.find(resource)
    except LookupError:
        nltk.download(package)
lemmatizer = WordNetLemmatizer()
words = input("Enter words separated by spaces: ").split()
for word in words:
    print(word, "->", lemmatizer.lemmatize(word))
