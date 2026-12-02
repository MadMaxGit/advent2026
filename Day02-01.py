COLORS = "roygbv"

file_path = input("Enter the file path: ")
with open(file_path, "r") as file:
    program = "".join(line.strip() for line in file)

position = 0
total_distance = 0

for color in program:
    target = COLORS.index(color)
    distance = (target - position - 1) % 6 + 1
    total_distance += distance
    position = target

print(f"Total distance: {total_distance}")
