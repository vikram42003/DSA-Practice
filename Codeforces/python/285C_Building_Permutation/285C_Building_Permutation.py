import sys

input = sys.stdin.readline


def read_ints():
    return map(int, input().strip().split())


n = int(input())
buckets = [0] * (n + 1)

res = 0
for a in read_ints():
    if a > n:
        res += a - n
        buckets[n] += 1
    elif a < 1:
        res += 1 - a
        buckets[1] += 1
    else:
        buckets[a] += 1

# We keep a running balance of how many extra/deficit balls we're carrying at an idx
# The extra steps that are added for each extra ball that we carry from left to right,
# or if its a deficit then for each ball we'd have moved from right to left to fill the
# empty spot at idx i, is added to res, minus the current ball that's found its place ofcourse
balance = 0
for i in range(1, n + 1):
    balance += buckets[i] - 1
    res += abs(balance)

print(res)

# other one is sort then keep a cur which will be what current n we need this arr[i] to get to, count offset
# add offset to a final res and keep moving right

# n = int(input())
# arr = sorted(read_ints())

# cur = 1
# res = 0
# for a in arr:
#     if cur > a:
#         res += cur - a
#     else:
#         res += a - cur
#     cur += 1

# print(res)
