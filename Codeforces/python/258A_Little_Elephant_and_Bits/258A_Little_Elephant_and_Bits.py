import sys

input = sys.stdin.readline
write = sys.stdout.write


num = list(input().strip())

flag = 0
res = []
for n in num:
    if n == "0" and flag == 0:
        flag = 1
        continue
    else:
        res.append(n)

print("".join(res) if flag == 1 else "".join(res[1:]))
