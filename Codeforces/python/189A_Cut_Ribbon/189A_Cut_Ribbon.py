import sys

input = sys.stdin.readline
write = sys.stdout.write


def read_ints():
    return map(int, input().strip().split())

"""
If we observe the pattern, we can see that 
n = (a times i) + (b times j) + (c times k)
So if we loop i and j until (n // a + 1), and the see if the remainder is divisible by k 
and then return i + j + k then we'll have our answer
"""


n, a, b, c = read_ints()
res = 0
for i in range((n // a) + 1):
    for j in range(((n - (a * i)) // b) + 1):
        rem = n - (a * i) - (b * j)
        if rem % c == 0:
            k = rem // c
            res = max(res, i + j + k)

print(res)