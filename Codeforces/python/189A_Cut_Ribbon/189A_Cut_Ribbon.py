import sys

input = sys.stdin.readline
write = sys.stdout.write


def read_ints():
    return map(int, input().strip().split())


"""
If we observe the pattern, we can see that 
n = (a times i) + (b times j) + (c times k)
So if we loop i and j until (n // a + 1), and the see if the remainder is divisible by k 
and then return i + j + k then we'll have our answer
"""

# n, a, b, c = read_ints()
# res = 0
# for i in range((n // a) + 1):
#     for j in range(((n - (a * i)) // b) + 1):
#         rem = n - (a * i) - (b * j)
#         if rem % c == 0:
#             k = rem // c
#             res = max(res, i + j + k)

# print(res)


"""
Dynamic Programming - Time = O(n) - Space = O(n)
State - we fix the state as how many max ways we could cut a cloth of length n
Transition - for each length i upto n, we look at how we could've reached it, 
for idx i we could reach it by whatever max count is at dp[i] = dp[i - a/b/c] + 1 
for the new a/b/c that we'll add that this step, repeat for next and so on
Base case - cut a cloth of size 0 will have 0 ways, -1 indicate invalid ways, 
the lengths where its not possible
"""

n, a, b, c = read_ints()
dp = [-1] * (n + 1)
dp[0] = 0
for i in range(1, n + 1):
    for p in (a, b, c):
        if i >= p and dp[i - p] != -1:
            dp[i] = max(dp[i], dp[i - p] + 1)

print(dp[n])
