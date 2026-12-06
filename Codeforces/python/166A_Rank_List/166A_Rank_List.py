import sys
from heapq import heappush, heappop

input = sys.stdin.readline
write = sys.stdout.write


def read_ints():
    return map(int, input().strip().split())


n, k = read_ints()

maxHeap = []
counter = {}
for _ in range(n):
    p, t = read_ints()
    p, t = -p, t
    if (p, t) in counter:
        counter[(p, t)] += 1
    else:
        counter[(p, t)] = 1
        heappush(maxHeap, (p, t))

pos = 0
count = 0
while pos < k:
    count = counter[heappop(maxHeap)]
    pos += count

print(count)