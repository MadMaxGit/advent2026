from collections import Counter

file_path = input("Enter the file path: ")
with open(file_path, "r") as file:
    numbers = [line.strip() for line in file if line.strip()]

counts = Counter(numbers)

top_3 = counts.most_common(3)

for number, count in top_3:
    print(f"{number}: {count} time(s)")

product = 1
for number, count in top_3:
    product *= int(number)

print(f"Product of top 3 numbers: {product}")

bottom_3 = counts.most_common()[:-4:-1]

for number, count in bottom_3:
    print(f"{number}: {count} time(s)")

bottom_product = 1
for number, count in bottom_3:
    bottom_product *= int(number)

print(f"Product of bottom 3 numbers: {bottom_product}")
