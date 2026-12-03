import os

INPUT_PATH = os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "INPUT_FILE", "day03.txt"
)


def read_grid(path):
    """Read the file into a 2D grid: grid[row][col] is a single character."""
    with open(path) as f:
        return [list(line.rstrip("\n")) for line in f if line.strip()]


def is_hash(grid, r, c):
    """True if (r, c) is inside the grid and holds a '#'."""
    return 0 <= r < len(grid) and 0 <= c < len(grid[r]) and grid[r][c] == "#"


def count_squares(grid):
    counter = 0
    for r, row in enumerate(grid):
        for c, ch in enumerate(row):
            if ch != "#":
                continue
            for c2 in range(c + 1, len(row)):
                if row[c2] != "#":
                    continue
                x = c2 - c

                if is_hash(grid, r + x, c) and is_hash(grid, r + x, c + x):
                    counter += 1
    return counter


def count_tilted_squares(grid):
    """Count all squares (straight and tilted) whose 4 corners are '#'."""
    hashes = [
        (r, c) for r, row in enumerate(grid) for c, ch in enumerate(row) if ch == "#"
    ]
    hash_set = set(hashes)
    counter = 0
    for r1, c1 in hashes:
        for r2, c2 in hashes:
            if (r1, c1) == (r2, c2):
                continue
            # Side vector from corner 1 to corner 2.
            dr, dc = r2 - r1, c2 - c1
            # Turn that side 90 degrees: (dr, dc) -> (dc, -dr).
            # For a flat side (0, x) this gives (x, 0), i.e. x rows straight down.
            pr, pc = dc, -dr
            if (r2 + pr, c2 + pc) in hash_set and (r1 + pr, c1 + pc) in hash_set:
                counter += 1
    # Each square is found once from each of its 4 sides.
    return counter // 4


def main():
    grid = read_grid(INPUT_PATH)
    print("Rows:", len(grid), "Cols:", max((len(r) for r in grid), default=0))
    print("Part 1 (straight squares):", count_squares(grid))
    print("Part 2 (straight + tilted squares):", count_tilted_squares(grid))


if __name__ == "__main__":
    main()
