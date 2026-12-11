# Enter your code here. Read input from STDIN. Print output to STDOUT
from collections import Counter
sr = int(input())
ss = list(map(int,input().split(' ')))
bs = int(input())
inv = Counter(ss)
te = 0
for  _ in range(bs):
    s,p = map(int,input().split())
    if inv[s] > 0:
        te+=p 
        inv[s]-=1
print(te)
