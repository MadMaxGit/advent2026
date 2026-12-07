import os
import re
from collections import deque

INPUT_PATH = os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "INPUT_FILE", "day05.txt"
)

LIMIT = 9999  # screen shows at most four digits


def make_button(label):
    """Turn a button label like '7', '*7', '/3', '1->9', 'oct', 'bksp' into a function."""
    if label == "oct":
        return lambda v: int(oct(v)[2:])
    if label == "bksp":
        return lambda v: v // 10
    if label.startswith("*"):
        a = int(label[1:])
        return lambda v: v * a
    if label.startswith("/"):
        a = int(label[1:])
        return lambda v: v // a
    if "->" in label:
        a, b = label.split("->")
        return lambda v: int(str(v).replace(a, b))
    a = int(label)
    return lambda v: a if v == 0 else int(str(v) + str(a))


def reachable_sum(labels):
    """BFS over every value reachable with any number of presses.

    A press whose result would exceed four digits does nothing, so such
    results are simply ignored.
    """
    buttons = [make_button(l) for l in labels]
    seen = {0}
    queue = deque([0])
    while queue:
        v = queue.popleft()
        for press in buttons:
            n = press(v)
            if n <= LIMIT and n not in seen:
                seen.add(n)
                queue.append(n)
    return sum(seen)


def main():
    with open(INPUT_PATH) as f:
        labels = re.findall(r"\[([^\]]+)\]", f.read())
    print(reachable_sum(labels))


if __name__ == "__main__":
    example = "[9] [*9] [/2] [1->9] [oct] [bksp]"
    assert reachable_sum(re.findall(r"\[([^\]]+)\]", example)) == 35332647
    main()
