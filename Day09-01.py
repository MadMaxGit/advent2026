import os
from collections import deque

INPUT_PATH = os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "INPUT_FILE", "day09.txt"
)

MASKS = {
    "|": 1 | 4,
    "-": 2 | 8,
    "F": 4 | 2,
    "7": 4 | 8,
    "L": 1 | 2,
    "J": 1 | 8,
}
DIRECTIONS = (
    (-1, 0, 1, 4),
    (0, 1, 2, 8),
    (1, 0, 4, 1),
    (0, -1, 8, 2),
)
BASE_TIMES = {"|": 2, "-": 3, "F": 5, "7": 7, "L": 11, "J": 13}


def repair(board):
    """Propagate trace constraints and return the known print time."""
    height = len(board)
    width = len(board[0])
    if any(len(row) != width for row in board):
        raise ValueError("Board rows must all have the same width")

    domains = []
    for row_index, row in enumerate(board):
        domain_row = []
        for column_index, tile in enumerate(row):
            if tile == "#":
                domain_row.append(set())
                continue
            if tile == ".":
                candidates = set(MASKS)
            elif tile in MASKS:
                candidates = {tile}
            else:
                raise ValueError(f"Unknown tile: {tile!r}")

            for dy, dx, direction, _ in DIRECTIONS:
                neighbor_y = row_index + dy
                neighbor_x = column_index + dx
                if (
                    neighbor_y < 0
                    or neighbor_y >= height
                    or neighbor_x < 0
                    or neighbor_x >= width
                    or board[neighbor_y][neighbor_x] == "#"
                ):
                    candidates = {
                        shape for shape in candidates
                        if not MASKS[shape] & direction
                    }
            if not candidates:
                raise ValueError(f"No valid shape at ({row_index}, {column_index})")
            domain_row.append(candidates)
        domains.append(domain_row)

    arcs = deque()
    for row_index in range(height):
        for column_index in range(width):
            if board[row_index][column_index] == "#":
                continue
            for dy, dx, direction, opposite in DIRECTIONS:
                neighbor_y = row_index + dy
                neighbor_x = column_index + dx
                if (
                    0 <= neighbor_y < height
                    and 0 <= neighbor_x < width
                    and board[neighbor_y][neighbor_x] != "#"
                ):
                    arcs.append(
                        (row_index, column_index, neighbor_y, neighbor_x,
                         direction, opposite)
                    )

    while arcs:
        row_index, column_index, neighbor_y, neighbor_x, direction, opposite = arcs.popleft()
        current = domains[row_index][column_index]
        neighbor = domains[neighbor_y][neighbor_x]
        remaining = {
            shape
            for shape in current
            if any(
                bool(MASKS[shape] & direction)
                == bool(MASKS[neighbor_shape] & opposite)
                for neighbor_shape in neighbor
            )
        }
        if remaining == current:
            continue
        if not remaining:
            raise ValueError(f"Inconsistent traces at ({row_index}, {column_index})")
        domains[row_index][column_index] = remaining

        for dy, dx, neighbor_direction, opposite_direction in DIRECTIONS:
            next_y = row_index + dy
            next_x = column_index + dx
            if (
                0 <= next_y < height
                and 0 <= next_x < width
                and board[next_y][next_x] != "#"
            ):
                arcs.append(
                    (next_y, next_x, row_index, column_index,
                     opposite_direction, neighbor_direction)
                )

    total = 0
    for row_index, row in enumerate(board):
        for column_index, tile in enumerate(row):
            domain = domains[row_index][column_index]
            if tile != "#" and len(domain) == 1:
                shape = next(iter(domain))
                position_factor = 1 + row_index + 1000 * column_index
                total += BASE_TIMES[shape] * position_factor
    return total


def main():
    with open(INPUT_PATH) as f:
        board = [line.strip() for line in f if line.strip()]
    print(repair(board))


if __name__ == "__main__":
    main()
