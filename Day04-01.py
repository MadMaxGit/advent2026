import os

INPUT_PATH = os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "INPUT_FILE", "day04.txt"
)


def fits(barcode, p):
    """True if repeating some p-length instruction list can produce barcode.

    Every position i is printed by instruction i % p, so all known colors
    that share the same i % p must be the same color.
    """
    chosen = [None] * p
    for i, color in enumerate(barcode):
        if color == "?":
            continue
        slot = i % p
        if chosen[slot] is None:
            chosen[slot] = color
        elif chosen[slot] != color:
            return False
    return True


def min_instructions(barcode):
    """Smallest p (1..len) whose repeating pattern matches the barcode."""
    for p in range(1, len(barcode) + 1):
        if fits(barcode, p):
            return p
    return len(barcode)


def main():
    with open(INPUT_PATH) as f:
        barcodes = [line.strip() for line in f if line.strip()]

    example = ["rgbrgbrgbr", "?rv", "o??v???y", "??bg?v??", "??b?????", "???"]
    print("Example total (expect 16):", sum(min_instructions(b) for b in example))

    print("Total instructions:", sum(min_instructions(b) for b in barcodes))


if __name__ == "__main__":
    main()
