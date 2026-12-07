import sys

input = sys.stdin.readline
write = sys.stdout.write


def read_ints():
    return map(int, input().strip().split())


n, m = read_ints()
for i in range(n):
    row = list(input().strip())
    for j in range(m):
        if row[j] == ".":
            row[j] = "B" if (i + j) % 2 == 0 else "W"
    print("".join(row))