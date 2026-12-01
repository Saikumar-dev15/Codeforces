#1840C Problem codde
import sys 
input = sys.stdin.readline

def solve():
    n,k,q = map(int, input().split())
    a = list(map(int, input().split()))
    
    ans=0
    streak =0
    
    for x in a:
        if x <= q:
           streak += 1
        else :
            if streak >= k:
                m = streak - k +1
                ans += m * (m+1)//2
            streak = 0
            
    if streak >= k:
        m = streak - k +1
        ans += m*(m+1) //2
        
    return ans

t = int(input())
for _ in range (t):
    print(solve())