#2136B
import sys
input = sys.stdin.readline

def solve():
    n,k = map(int, input().split())
    s  = input().strip() 
    x = []
    y = []
    
    if '1'*k in s:
        return "No"
    
    for i in range (len(s)):
        if s[i] == '1':
            x.append(i)
            
        else:
            y.append(i)
    
    p = [0]*n
    value = 1
    
    for i in (x):
        p[i] =value
        value += 1
        
    for i in (y):
        p[i] = value
        value += 1
        
    return "yes\n" + " ".join(map(str, p))

t =int(input())
for _ in range (t):
    print(solve())