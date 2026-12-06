import sys

input = sys.stdin.readline
write = sys.stdout.write


def read_ints():
    return map(int, input().strip().split())


n, k = read_ints()
fence = list(read_ints())

curcur = sum(fence[:k])
mincur = curcur
bestIdx = 0

for r in range(k, n):
    curcur += fence[r] - fence[r - k]
    if curcur < mincur:
        mincur = curcur
        bestIdx = r - k + 1

print(bestIdx + 1)
