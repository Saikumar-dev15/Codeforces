#2060C
import sys
input = sys.stdin.readline

def solve():
    n, k = map(int,input().split())
    x = list(map(int, input().split()))
    
    x.sort()
    alice = 0
    bob = n -1
    score =0
    
    while alice < bob:
            s = x[alice] + x[bob]
            if s == k:
                score += 1
                alice +=1
                bob -=1
            elif s < k:
                alice += 1
            else:
                bob -= 1
        
    return score 
            

t = int(input())
for _ in range (t):
    print(solve())