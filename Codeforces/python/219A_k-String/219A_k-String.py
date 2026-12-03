import sys
from collections import Counter

input = sys.stdin.readline
write = sys.stdout.write


k = int(input())
string = input().strip()

counter = Counter(string)
if any((v % k) != 0 for v in counter.values()):
    print(-1)
    exit()

res = "".join(key * (val // k) for key, val in counter.items())
print(res*k)