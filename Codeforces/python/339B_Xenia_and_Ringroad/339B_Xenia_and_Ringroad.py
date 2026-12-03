import sys

input = sys.stdin.readline
write = sys.stdout.write

"""
We really just gotta do nothing but cycle around the total houses
We do start from 0, and when cycling check if task is before our current pointer
we add the remaining houses to the total, and then set cur to 0, then do what we were doing
"""


houses, totalTasks = map(int, input().strip().split())
tasks = list(map(int, input().strip().split()))

res = 0
cur = 1

for t in tasks:
    if t == cur:
        continue
    elif t > cur:
        res += t - cur
        cur = t
    else:
        res += houses - cur
        cur = 0
        res += t - cur
        cur = t

print(res)