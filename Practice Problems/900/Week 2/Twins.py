#160A
import sys 
input = sys.stdin.readline

def solve():
    n = int(input())
    a = list(map(int,input().split()))
    a.sort(reverse=True)
    
    total = sum(a)
    max_count =0 
    min_count =0
    
    for i in a:
        max_count += i
        min_count += 1
        if max_count > total - max_count:
            print(min_count)
            break
        

solve()