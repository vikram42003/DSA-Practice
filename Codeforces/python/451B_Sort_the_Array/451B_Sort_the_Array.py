import sys

input = sys.stdin.readline
write = sys.stdout.write


def read_ints():
    return map(int, input().strip().split())


"""
There are 4 possibilities for a valid array -
1. 1 2 3 4 5 6                  - Its increasing, just print ans as 1, 1
2. 3 2 1 4 5 6                  - Decreasing then increasing, reverse decreasing part from 1 to 3
3. 1 2 3 6 5 4                  - We see that it starts decreasing at 4 so reverse from 4 until end or next increase
   1 2 4 3 5 6
4. 1 2 4 3 5 6 8 7              - Anything that has more than 2 separate groups of descending is invalid
5. 3 1 2 4                      - A case where even after finding the only group of descending it still wont make the array
                                increasing on reversing, so reverse and then do a manual pass for even the valid looking arrays
"""

n = int(input())
nums = list(read_ints())

start, end = -1, -1
for i in range(1, n):
    if nums[i - 1] > nums[i]:
        if end != -1:
            print("no")
            exit()
        if start == -1:
            start = i - 1
    else:
        if start != -1 and end == -1:
            end = i - 1


def reverse(start, end):
    while start < end:
        nums[start], nums[end] = nums[end], nums[start]
        start += 1
        end -= 1


if start == -1 and end == -1:
    print("yes")
    print(1, 1)
# If we started but never ended that means that the descending group ends at the array end
elif start != -1 and end == -1:
    reverse(start, n - 1)
    if all(nums[i] < nums[i + 1] for i in range(n - 1)):
        print("yes")
        print(start + 1, n)
    else:
        print("no")
else:
    reverse(start, end)
    if all(nums[i] < nums[i + 1] for i in range(n - 1)):
        print("yes")
        print(start + 1, end + 1)
    else:
        print("no")
