#2034B
import sys 
input = sys.stdin.readline

def solve():
    n,m,k = map(int, input().split())
    s = input().strip()
    
    runs = 0
    count = 0
    i= 0
    while i< n:
        if s[i] == "0":
            runs += 1
            
        else:
            runs = 0
            
        if runs == m:
            count += 1
            i += k
            runs = 0
            
        else:
            i += 1
    
            
    return count
     
    

t = int(input())
for _ in range (t):
    print(solve())