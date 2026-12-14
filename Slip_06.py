#==============================================================================
# QUESTION / PROGRAM 1: bfs.py
#==============================================================================

from collections import deque
graph={1: [2, 3, 4], 2: [1, 4, 5], 3: [1, 4], 4: [1, 2, 3, 7], 5: [2, 6, 7], 6: [5, 7], 7: [4, 5, 6]}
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
# QUESTION / PROGRAM 2: remove_stopwords_file_nltk.py
#==============================================================================

# First run: pip install nltk
import nltk
from nltk.corpus import stopwords
from nltk.tokenize import wordpunct_tokenize
for resource, package in [("corpora/stopwords", "stopwords")]:
    try:
        nltk.data.find(resource)
    except LookupError:
        nltk.download(package)
path = input("Text file path (default input.txt): ") or "input.txt"
with open(path, encoding="utf-8") as f:
    text = f.read()
stop = set(stopwords.words("english"))
tokens = wordpunct_tokenize(text)
result = [w for w in tokens if w.lower() not in stop]
print(" ".join(result))
