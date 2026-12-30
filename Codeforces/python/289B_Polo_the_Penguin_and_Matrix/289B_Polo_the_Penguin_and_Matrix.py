import sys

input = sys.stdin.readline
write = sys.stdout.write


def read_ints():
    return map(int, input().strip().split())


"""
Intuition:
1. Invariant: Adding or subtracting d never changes (x % d). So if any two
   elements have different remainders modulo d, it's impossible to make
   them equal -> print -1.
2. Optimal Target: Once all elements share the same remainder r, each value
   is just (k * d + r). Minimizing total moves is the same as minimizing
   sum(|x - target|), which is always minimized by the median of the
   flattened, sorted matrix.
3. Because we pick the median directly from the array, it already has the
   common remainder r, so every |x - target| is guaranteed to be divisible by d.

Time: O((n*m) log(n*m)) for sorting
Space: O(n*m) for the flattened array
"""

n, m, d = read_ints()
nums = []
commonRemainer = -1
for _ in range(n):
    for i in read_ints():
        if commonRemainer == -1:
            commonRemainer = i % d
        if i % d != commonRemainer:
            print(-1)
            exit()

        nums.append(i)

nums.sort()
mid = nums[(n * m) // 2]

res = 0
for i in nums:
    res += abs(i - mid) // d

print(res)
