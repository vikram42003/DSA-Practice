import sys

input = sys.stdin.readline
write = sys.stdout.write


n = int(input())
nums = [str(i) for i in range(n)]

for i in range(n):
    print(" " * ((n - i) * 2), end="")
    cur = nums[:i]
    if i == 0:
        print(nums[i])
    else:
        print(f"{' '.join(cur)} {nums[i]} {' '.join(cur[::-1])}")

print(f"{' '.join(nums)} {n} {' '.join(nums[::-1])}")

for i in range(n - 1, -1, -1):
    print(" " * ((n - i) * 2), end="")
    cur = nums[:i]
    if i == 0:
        print(nums[i])
    else:
        print(f"{' '.join(cur)} {nums[i]} {' '.join(cur[::-1])}")
