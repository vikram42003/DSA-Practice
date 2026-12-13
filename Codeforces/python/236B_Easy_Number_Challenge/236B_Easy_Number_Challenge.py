import sys

input = sys.stdin.readline
write = sys.stdout.write


def read_ints():
    return map(int, input().strip().split())


a, b, c = read_ints()

# Pre calculate the divisors for each number upto the limit
# We do this by just adding 1 to each multiple of i
limit = a * b * c
div = [0] * (limit + 1)
for i in range(1, limit + 1):
    for j in range(i, limit + 1, i):
        div[j] += 1

res = 0
for i in range(1, a + 1):
    for j in range(1, b + 1):
        for k in range(1, c + 1):
            res += div[i * j * k]

print(res % 1073741824)