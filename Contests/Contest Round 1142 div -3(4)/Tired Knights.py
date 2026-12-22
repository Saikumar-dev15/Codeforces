import sys
input = sys.stdin.readline

def solve():
    n = int(input())
    a = list(map(int, input().split()))
    
    left = 1
    right = n-2
    ans = max(a[0]-1 , a[-1]-1)
    
    while left <= right:
        ans = max(ans, a[left]-2, a[right]-2)
        left += 1
        right -= 1
    return ans
            

t = int(input())
for _ in range (t):
    print(solve())