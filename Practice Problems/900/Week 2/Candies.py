#1343A

import sys 
input = sys.stdin.readline

def solve():
    n = int(input())
    
    x = 1
    k = 2
    
    while True:
        total = x*(2**k -1)
        
        if n % total == 0:
            return n//total 
        
        k += 1
            
t = int(input())
for _ in range (t):
    print(solve())