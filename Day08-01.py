import os

INPUT_PATH = os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "INPUT_FILE", "day08.txt"
)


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


def password(seed, start, length):
    """Extend the seed until it covers the password, then slice it out.

    Step N copies the N letters starting at the Nth letter (1-based),
    reversed, onto the end of the string.
    """
    s = list(seed)
    end = start - 1 + length  # 0-based exclusive end of the password
    n = 1
    while len(s) < end:
        s.extend(reversed(s[n - 1 : 2 * n - 1]))
        n += 1
    return "".join(s[start - 1 : end])


def main():
    assert password("abcde", 60, 8) == "dceacbed"
    with open(INPUT_PATH) as f:
        print(password(*parse(f.read())))


if __name__ == "__main__":
    main()
