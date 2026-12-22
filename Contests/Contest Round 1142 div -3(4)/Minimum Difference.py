import sys
input = sys.stdin.readline

def solve():
    n, s = map(int, input().split())
    minimum = n * (n + 1) // 2

    if s < minimum:
        print(-1)
        return

    q,r = divmod(s - minimum, n)
    start = q + 1

    if r == 0:
        print(*range(start, start + n))
    else:
        a = list(range(start, start + n + 1))
        a.remove(start + n - r)
        print(*a)

t = int(input())

for _ in range(t):
    solve()