#339A
import sys
input = sys.stdin.readline

def solve():
    a = input().strip().split('+')
    a.sort()
    
    print('+'.join(a))
        
solve()