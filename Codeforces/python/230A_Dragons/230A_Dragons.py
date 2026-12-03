import sys

input = sys.stdin.readline
write = sys.stdout.write


strength, totalDragons = map(int, input().strip().split())
dragonStrengthAndKillBonus = []
for _ in range(totalDragons):
    dragonStrength, killBonus = map(int, input().strip().split())
    dragonStrengthAndKillBonus.append((dragonStrength, killBonus))
dragonStrengthAndKillBonus.sort()

for dragonStrength, killBonus in dragonStrengthAndKillBonus:
    if dragonStrength >= strength:
        print("NO")
        exit()
    
    strength += killBonus

print("YES")