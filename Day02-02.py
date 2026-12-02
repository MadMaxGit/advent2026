from collections import Counter

COLORS = "roygbv"


def distance(position, target):
    # distance from current colour to the next waypoint of target colour (1..6)
    return (target - position - 1) % 6 + 1


file_path = input("Enter the file path: ")
with open(file_path, "r") as file:
    program = "".join(line.strip() for line in file)

counts = Counter(program)

position = 0          # robot starts at a red waypoint
total_distance = 0
rearranged = []

while counts:
    # pick the instruction that moves the robot the farthest from where it is now
    color = max(counts, key=lambda c: distance(position, COLORS.index(c)))
    total_distance += distance(position, COLORS.index(color))
    position = COLORS.index(color)
    rearranged.append(color)

    counts[color] -= 1
    if counts[color] == 0:
        del counts[color]

print(f"Rearranged program: {''.join(rearranged)}")
print(f"Total distance: {total_distance}")
