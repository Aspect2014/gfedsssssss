import re
import heapq
from colorama import Fore,init
init(autoreset = True)
def summarize(text,n=3):
    sentences=re.split(r'(?<=[.!?]) +', text)
    words=re.findall(r'\w+', text.lower())
    f={}
    for w in words:
        if len(w)>2:
            f[w]=f.get(w,0)+ 1
    if f:
        max_f=max(f.values())
        for w in f:
            f[w]/=max_f
    scores={}
    for sent in sentences:
        for w in re.findall(r'\w+', text.lower()):
            if w in f:
                scores[sent]=scores.get(sent,0)+f[w]
    top_sentences=heapq.nlargest(n,scores,key=scores.get)
    summary=[s for s in sentences if s in top_sentences]
    return " ".join(summary)
print(Fore.CYAN+"text summarizer")
print(Fore.YELLOW+"-"*40)
text=input("enter your text: ")
if not text:
    print("no text provided you better do that")
else:
    try:
        n=int(input("how many sentences in summary by default 3:"))
    except:
        n=3
    print(Fore.YELLOW+"generating summary...")
    result=summarize(text,n)
    print(Fore.RED+"summary:")
    print(Fore.WHITE+result)
    print(Fore.GREEN+"-"*40)
    print(Fore.CYAN+"done")
