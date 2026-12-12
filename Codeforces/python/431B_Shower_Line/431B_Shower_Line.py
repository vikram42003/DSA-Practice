import sys
from itertools import permutations

input = sys.stdin.readline
write = sys.stdout.write


def read_ints():
    return map(int, input().strip().split())


curmax = 0
grid = [list(read_ints()) for _ in range(5)]
for p in permutations(range(5)):
    s1, s2, s3, s4, s5 = p
    
    cur = 0
    
    cur += grid[s1][s2] + grid[s2][s1]
    cur += grid[s3][s4] + grid[s4][s3]
    
    cur += grid[s2][s3] + grid[s3][s2]
    cur += grid[s4][s5] + grid[s5][s4]
    
    cur += grid[s3][s4] + grid[s4][s3]
    
    cur += grid[s4][s5] + grid[s5][s4]

    curmax = max(curmax, cur)

print(curmax)