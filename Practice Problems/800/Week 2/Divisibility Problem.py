import sys
input = sys.stdin.readline

def solve():
    a,b = list(map(int, input().split()))
    ans = (b-(a%b))%b
    return ans

t= int(input())
for _ in range(t):
    print(solve())