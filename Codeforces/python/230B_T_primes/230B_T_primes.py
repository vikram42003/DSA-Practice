import sys
import math

input = sys.stdin.readline
write = sys.stdout.write


def read_ints():
    return map(int, input().strip().split())


n = int(input())
nums = list(read_ints())

seen = {}


def isPrime(n):
    if n < 2:
        return False
    elif n % 2 == 0:
        return n == 2

    for i in range(3, math.isqrt(n) + 1, 2):
        if n % i == 0:
            return False

    return True


for n in nums:
    if n in seen:
        write(seen[n])
        continue

    root = math.isqrt(n)
    if root * root == n and isPrime(root):
        seen[n] = "YES\n"
    else:
        seen[n] = "NO\n"

    write(seen[n])
