import sys

input = sys.stdin.readline
write = sys.stdout.write


def read_ints():
    return map(int, input().strip().split())


input()
twentyFive = fifty = hundred = 0
for i in read_ints():
    match i:
        case 25:
            twentyFive += 1
        case 50:
            fifty += 1
            if twentyFive >= 1:
                twentyFive -= 1
            else:
                print("NO")
                exit()
        case 100:
            hundred += 1
            if fifty >= 1 and twentyFive >= 1:
                fifty -= 1
                twentyFive -= 1
            elif twentyFive >= 3:
                twentyFive -= 3
            else:
                print("NO")
                exit()

print("YES")