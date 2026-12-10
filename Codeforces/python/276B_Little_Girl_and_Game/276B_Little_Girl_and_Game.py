import sys
from typing import Counter

input = sys.stdin.readline
write = sys.stdout.write


def read_ints():
    return map(int, input().strip().split())

chars = input().strip()
counter = Counter(chars)

turn = 1
win = False
# if we have 1 odd, then we can continue looking, but at 2 odds, then we break out of the inner loop, record which
# char had the second odd, and then remove that and go to next turn
while not win:
    oddCount = 0
    toRemoveThisTurn = None
    for char, count in counter.items():
        if (count & 1) == 1:
            oddCount += 1
        
        if oddCount == 2:
            toRemoveThisTurn = char
            break
    
    if toRemoveThisTurn != None:
        counter[toRemoveThisTurn] -= 1
        turn = 2 if turn == 1 else 1
    else:
        win = True

print("First" if turn == 1 else "Second")