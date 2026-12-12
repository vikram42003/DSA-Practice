import sys

input = sys.stdin.readline
write = sys.stdout.write


def read_ints():
    return map(int, input().strip().split())


"""
Intuition (Codeforces 246B - Increase and Decrease):

1. Invariant (Constant Sum):
    Every operation adds +1 to one element and -1 to another. 
    No matter how many times you do this, the total sum S of the array never changes.

2. Unlimited Freedom:
    Because you can perform the operation infinitely on any pair (i, j) and 
    numbers are allowed to go negative or arbitrarily large, you can redistribute 
    the total sum S into ANY integers you want, as long as they still add up to S.

3. Only Two Cases:
    - Case A (S % n == 0): 
        The sum divides evenly among all n elements, so all n elements can become S // n.
        Answer: n.

    - Case B (S % n != 0): 
        Making all n elements equal is impossible (the sum wouldn't be divisible by n).
        However, you can make (n - 1) elements equal to any target value (e.g., 0) 
        and dump the entire leftover remainder into the single last element.
        Answer: n - 1.
"""

n = int(input())
nums = list(read_ints())

if sum(nums) % n == 0:
    print(n)
else:
    print(n - 1)