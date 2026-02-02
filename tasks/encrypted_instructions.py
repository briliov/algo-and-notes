# 156150924

import sys

NUMBERS = set('0123456789')


def deshifrator(stroke: str) -> str:
    """Раскрывает сжатые инструкции для марсохода."""
    stack: list = []
    current_number = 0
    current_stroke = ""

    for char in stroke:
        if char in NUMBERS:
            current_number = current_number * 10 + int(char)
        elif char == '[':
            stack.append((current_stroke, current_number))
            current_stroke = ""
            current_number = 0
        elif char == ']':
            prev_stroke, repeat_count = stack.pop()
            current_stroke = prev_stroke + current_stroke * repeat_count
        else:
            current_stroke += char

    return current_stroke


if __name__ == "__main__":
    stroke: str = sys.stdin.readline().rstrip()
    result: str = deshifrator(stroke)
    sys.stdout.write(result)
