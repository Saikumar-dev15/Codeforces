#71A
import sys
input = sys.stdin.readline

def solve():
    a =input().strip()
    
    if len(a) > 10:
        print(a[0]+str(len(a)-2)+a[-1])
    else:
        print(a)

n = int(input())
for _ in range (n):
    solve()