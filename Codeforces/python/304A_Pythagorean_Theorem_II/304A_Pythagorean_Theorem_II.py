import sys
from math import gcd, isqrt

input = sys.stdin.readline


# You're gonna have to go through these links to understand this
# https://en.wikipedia.org/wiki/Pythagorean_triple#Generating_a_triple
# https://gemini.google.com/app/8df48afcec7ac241
n = int(input())
res = 0

for u in range(2, isqrt(n) + 1):
    u2 = u * u
    start_v = 1 if u % 2 == 0 else 2
    for v in range(start_v, u, 2):
        c = u2 + v * v
        if c > n:
            break
        if gcd(u, v) == 1:
            res += n // c

print(res)


# TLE
# n = int(input())
# n2 = n * n
# res = 0

# for a in range(1, n + 1):
#     a2 = a * a
#     if 2 * a2 > n2:
#         break

#     for b in range(a, n + 1):
#         b2 = b * b
#         if a2 + b2 > n2:
#             break

#         c = isqrt(a2 + b2)
#         if c * c == (a2 + b2):
#             res += 1

# print(res)
