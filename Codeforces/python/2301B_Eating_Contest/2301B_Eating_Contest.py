import sys

input = sys.stdin.readline
write = sys.stdout.write


def read_ints():
    return map(int, input().strip().split())

"""
def solve(n, m, ux, uy):
    # If the uranium slice is on the border, Alice eats it on turn 1 and wins
    if ux == 0 or uy == 0 or ux == n - 1 or uy == m - 1:
        return "Alice"

    # Otherwise, it's strictly inside, leaving (n * m - 5) safe stall slices
    # (total grid minus the uranium slice and its 4 neighbors).
    # Even stalls -> Bob takes the last safe slice, forcing Alice to lose.
    # Since 5 is odd, (n * m - 5) is even iff (n * m) is odd.
    return "Bob" if (n * m) & 1 else "Alice"
"""

def solve(n, m, ux, uy):
    # If uranium is at the border
    if n - 1 == ux or m - 1 == uy or ux == 0 or uy == 0:
        return "Alice"

    # d to check for all neighbours of the uranium block and the block itself 
    d = [(0, 0), (1, 0), (0, 1), (-1, 0), (0, -1)]

    # Any move that removes one of the borders of the uranium block is the winning move for the other player, before that
    # they will either make progress towards the uranium (with or without choice) or stall to prevent the other to get the
    # winning move, all of these will be considered stall for what im doing since it essentially delays the win
    stall = 0

    for i in range(n):
        for j in range(m):
            isWinningMove = False
            for dx, dy in d:
                udx = ux + dx
                udy = uy + dy
                if udx == i and udy == j:
                    isWinningMove = True

            stall += 1 if isWinningMove == False else 0

    # If after removing all stall blocks, it is Alice's turn next then bob will win (stall was even so Bob played last before this)
    # Otherwise Alice will win
    if (stall & 1) == 0:
        return "Bob"
    else:
        return "Alice"

def solution():
    questions = int(input())
    for _ in range(questions):
        n, m = read_ints()
        ux, uy = read_ints()
        write(f"{solve(n, m, ux - 1, uy - 1)}\n")


if __name__ == "__main__":
    solution()
