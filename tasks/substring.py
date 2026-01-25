import sys


def substring(stroke: str) -> int:

    left = 0
    chars: set[str] = set()
    max_lenght = len(chars)

    for right in range(len(stroke)):
        while stroke[right] in chars:
            chars.remove(stroke[left])
            left += 1
        chars.add(stroke[right])
        max_lenght = max(max_lenght, len(chars))
    return max_lenght


if __name__ == "__main__":
    stroke_1: str = sys.stdin.readline().rstrip()

    result: int = substring(stroke_1)

    sys.stdout.write(str(result))
