import sys 
input = sys.stdin.readline

def solve():
    n = int(input())
    s = input().strip()
    
    count = 1
    
    for i in range (1, n):
        if s[i] == s[0]:
            count +=1
        
        else :
            break
                        
    return count

t = int(input())
for _ in range (t):
    print(solve())