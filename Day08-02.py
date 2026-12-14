import os
from math import isqrt

INPUT_PATH = os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "INPUT_FILE", "day08.txt"
)
START_OFFSET = 100_000_000_000_000


def parse(text):
    """Read 'Seed', 'Password start' and 'Password length' lines."""
    params = {}
    for line in text.splitlines():
        if ":" in line:
            key, value = line.split(":", 1)
            params[key.strip()] = value.strip()
    return (
        params["Seed"],
        int(params["Password start"]),
        int(params["Password length"]),
    )


def character_at(seed, index):
    """Return a zero-based character without constructing the full string."""
    seed_length = len(seed)
    while index >= seed_length:
        offset = index - seed_length
        step = (isqrt(8 * offset + 1) - 1) // 2 + 1
        previous_length = seed_length + step * (step - 1) // 2
        index = 2 * step - 2 - (index - previous_length)
    return seed[index]


def password(seed, start, length):
    """Read a 1-based password range from the implicitly expanded string."""
    return "".join(character_at(seed, start - 1 + i) for i in range(length))


def main():
    assert password("abcde", 100_000_000_000_060, 8) == "edebcaac"
    with open(INPUT_PATH) as f:
        seed, start, length = parse(f.read())
    print(password(seed, start + START_OFFSET, length))


if __name__ == "__main__":
    main()
