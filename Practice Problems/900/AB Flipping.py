import sys
input = sys.stdin.readline

def solve():
    n = int(input())
    s = input().strip()
    
    a_position = s.find('A')
    b_position = s.rfind('B')
    
    
    if a_position == -1 or b_position == -1 or a_position != b_position:
        return 0
    return max(0, b_position-a_position) 
            

t = int(input())
for _ in range(t):
    print(solve())