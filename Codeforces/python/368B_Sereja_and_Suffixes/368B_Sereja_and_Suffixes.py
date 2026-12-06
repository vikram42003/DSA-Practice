import sys

input = sys.stdin.readline
write = sys.stdout.write


def read_ints():
    return map(int, input().strip().split())


n, m = read_ints()
a = list(read_ints())

seen = set()
suffixDistinct = [0] * n
for i in range(n - 1, -1, -1):
    seen.add(a[i])
    suffixDistinct[i] = len(seen)

for _ in range(m):
    print(suffixDistinct[int(input().strip()) - 1])