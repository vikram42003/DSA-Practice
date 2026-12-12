import sys

input = sys.stdin.readline
write = sys.stdout.write


n = int(input())

if n == 1:
    print(1)
    exit()

for i in range(n + 1, (2 * n) + 1, 1):
    print(i, end=" ")


# Prime method (using sieve of Eratosthenes)

# n = int(input())

# N = 10**7
# is_prime = [True] * (N + 1)

# is_prime[0] = False
# is_prime[1] = False

# for i in range(2, int(N**0.5) + 1):
#     if is_prime[i]:
#         for j in range(i * i, N + 1, i):
#             is_prime[j] = False

# ans = []

# for i in range(2, N + 1):
#     if is_prime[i]:
#         ans.append(i)

#         if len(ans) == n:
#             break

# print(*ans)
