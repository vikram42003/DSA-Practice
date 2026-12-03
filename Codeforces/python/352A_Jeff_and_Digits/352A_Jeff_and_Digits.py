import sys

input = sys.stdin.readline

"""
We can use any number of zero and five cards we dont have to use all
To form a number divisible by 90
    - It gotta have at least 1 zero at the end
    - The sum of digits must be divisible by 9. Since 5 is the only digit we have, only 5 * 9 = 45 will be divisible,
    so we have to find groups of 9 * n fives (9 fives, 18 fives so on)
"""


digits = int(input().strip())
cards = list(map(int, input().strip().split()))

fives, zeroes = 0, 0
for c in cards:
    if c == 5:
        fives += 1
    elif c == 0:
        zeroes += 1    

# Edge Case 1 - If there are no zeroes then we cannot form a number divisible than 90 since we need at least 1 zero at the end
if zeroes == 0:
    print(-1)
# Edge Case 2 - the number of fives is less than 9 but we do have a zero so print 0
elif fives < 9:
    print(0)
# We have multple fives and do have a zero so print n multiple of 9 times 5 and all the zeroes we have
else:
    res = [5] * ((fives // 9) * 9) + [0] * zeroes
    print(*res, sep="")



"""

5500
5500
5050
0550
0505
0055
0000

"""
