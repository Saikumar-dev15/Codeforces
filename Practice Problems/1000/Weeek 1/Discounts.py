#2143B
import sys
input = sys.stdin.readline

def solve():
    n,k = list(map(int, input().split()))
    a = list(map(int, input().split()))
    b = list(map(int, input().split()))
    
    a.sort(reverse=True)
    b.sort()
    total = 0
    
    for x in (a):
        total += x 
        
    saved = 0
    idx = 0
    for x in (b):
        if x + idx > n:
            break 
        idx += x
        saved += a[idx-1] 
        
    return total - saved
           

t = int(input())
for _ in range(t):
    print(solve())