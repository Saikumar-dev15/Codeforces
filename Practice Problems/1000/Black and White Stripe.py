#1690D problem code
import sys
input = sys.stdin.readline

def solve():
    n,k = map(int, input().split())
    s = input().strip()
    
    window_sum =0
    min_sum =0 
    for i in range(k):
        if s[i] == 'W':
            window_sum += 1
    min_sum = window_sum
    
    for i in range (k, len(s)):
        if s[i-k] == 'W':
            window_sum -= 1
        if s[i] == 'W':
            window_sum += 1
        
        min_sum = min(min_sum, window_sum)
        
    return min_sum
    

j = int(input())
for _ in range(j):
    print(solve())
    