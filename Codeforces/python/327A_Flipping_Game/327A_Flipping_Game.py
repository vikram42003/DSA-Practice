import sys

input = sys.stdin.readline
write = sys.stdout.write


def read_ints():
    return map(int, input().strip().split())


n = int(input())
nums = list(read_ints())

ones = 0
for n in nums:
    if n == 1:
        ones += 1

cur = 0
curmax = 0
for n in nums:
    if n == 0:
        cur += 1
        curmax = max(curmax, cur + ones)
    else:
        cur -= 1
        if cur < 0:
            cur = 0

print(max(curmax, ones - 1))