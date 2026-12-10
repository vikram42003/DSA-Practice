import sys

input = sys.stdin.readline
write = sys.stdout.write


def read_ints():
    return map(int, input().strip().split())


# time - time in seconds
# ix, iy - initial x and y pos
# tx, ty - target x and y pos
# winds - NSEW - wind directions for ith second
time, ix, iy, tx, ty = read_ints()
winds = input().strip()

res = 0
for w in winds:
    if tx == ix and ty == iy:
        break
    else:
        res += 1
    
    match w:
        case "N":
            if ty > iy:
                iy += 1
        case "S":
            if ty < iy:
                iy -= 1
        case "E":
            if tx > ix:
                ix += 1
        case "W":
            if tx < ix:
                ix -= 1

if tx == ix and ty == iy:
    print(res)
else:
    print(-1)