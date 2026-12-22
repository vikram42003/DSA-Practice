import sys
from itertools import accumulate

input = sys.stdin.readline
write = sys.stdout.write


def read_ints():
    return map(int, input().strip().split())


n = int(input())
stones = list(read_ints())
sortedStones = sorted(stones)

# Create prefix and suffix arrays for stones and sorted stones  
prefixStones = list(accumulate(stones))
prefixSortedStones = list(accumulate(sortedStones))

for _ in range(int(input())):
    t, l, r = read_ints()
    l -= 1
    r -= 1
    if t == 1:
        if l - 1 >= 0:
            print(prefixStones[r] - prefixStones[l - 1])
        else:
            print(prefixStones[r])
    else:
        if l - 1 >= 0:
            print(prefixSortedStones[r] - prefixSortedStones[l - 1])
        else:
            print(prefixSortedStones[r])

