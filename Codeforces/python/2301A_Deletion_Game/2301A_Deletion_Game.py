import sys

input = sys.stdin.readline
write = sys.stdout.write


def read_ints():
    return map(int, input().strip().split())


def solve(n, nums):
    if n <= 1:
        return 0

    seen = set(nums)
    res = 0
    for i in range(n - 1, -1, -1):
        # We cant use this x val, it has already been eliminated
        if nums[i] not in seen:
            continue

        for j in range(i, -1, -1):
            # Same case here
            if nums[j] not in seen:
                continue

            if nums[i] + nums[j] in seen:
                res += 1
                seen.remove(nums[i] + nums[j])

    return res


def solution():
    questions = int(input())
    for _ in range(questions):
        n = int(input())
        nums = list(read_ints())
        write(f"{solve(n, nums)}\n")


if __name__ == "__main__":
    solution()
