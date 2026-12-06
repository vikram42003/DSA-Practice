import sys

input = sys.stdin.readline
write = sys.stdout.write


first = input().strip()
second = input().strip()

if len(first) != len(second):
    print("NO")
    exit()

f1 = s1 = f2 = s2 = -1
for i in range(len(first)):
    if first[i] == second[i]:
        continue
    elif first[i] != second[i] and f1 == -1 and s1 == -1:
        f1 = first[i]
        s1 = second[i]
    elif first[i] != second[i] and f2 == -1 and s2 == -1:
        f2 = first[i]
        s2 = second[i]
    else:
        print("NO")
        exit()

if f1 == s2 and s1 == f2:
    print("YES")
else:
    print("NO")
