#1760D 
import sys
input = sys.stdin.readline

def solve():
    n = int(input())
    a = list(map(int, input().split()))
    
    b =  [float('inf')]
    
    for x in (a):
        if x != b[-1]:
            b.append(x)
    b.append(float('inf')) 
    
    count = 0
    for i in range (0, len(b)-1):
        if b[i-1] > b[i] < b[i+1]:
            count +=1
            
    return "yes" if count == 1 else "no"         

t = int(input())
for _ in range (t):
    print(solve())