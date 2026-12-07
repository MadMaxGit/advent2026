import os
import re

INPUT_PATH = os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "INPUT_FILE", "day05.txt"
)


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


def reachable_sum(labels, presses=3):
    buttons = [make_button(l) for l in labels]
    seen = {0}
    frontier = {0}
    for _ in range(presses):
        frontier = {press(v) for v in frontier for press in buttons}
        seen |= frontier
    return sum(seen)


def main():
    with open(INPUT_PATH) as f:
        labels = re.findall(r"\[([^\]]+)\]", f.read())
    print(reachable_sum(labels))


if __name__ == "__main__":
    example = "[9] [*9] [/2] [1->9] [oct] [bksp]"
    assert reachable_sum(re.findall(r"\[([^\]]+)\]", example)) == 4268
    main()
