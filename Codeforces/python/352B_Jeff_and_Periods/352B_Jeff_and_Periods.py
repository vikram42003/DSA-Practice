import sys

input = sys.stdin.readline
write = sys.stdout.write


def read_ints():
    return map(int, input().strip().split())


n = read_ints()
a = list(read_ints())

# 0 = seen 0 times
# -1 = disqualified (not in an ap)
prevIdx = {}
diff = {}
invalid = 0
for i, x in enumerate(a):
    if x not in prevIdx:
        prevIdx[x] = i
        diff[x] = 0
    elif diff[x] == -1:
        continue
    elif diff[x] == 0:
        diff[x] = i - prevIdx[x]
        prevIdx[x] = i
    else:
        cur, prev = i, prevIdx[x]
        if cur - prev != diff[x]:
            diff[x] = -1
            invalid += 1
        else:
            prevIdx[x] = i

print(len(diff) - invalid)
for k in sorted(diff.keys()):
    if diff[k] != -1:
        print(f"{k} {diff[k]}")