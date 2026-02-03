# 156287632

import sys
from typing import List, Tuple

NUMBERS = set('0123456789')


def deshifrator(stroke: str) -> str:
    '''Раскрывает сжатые инструкции для марсохода.'''
    stack: List[Tuple[str, str]] = []
    current_stroke = current_number = ''

    for char in stroke:
        if char in NUMBERS:
            current_number = current_number + char
        elif char == '[':
            stack.append((current_stroke, current_number))
            current_stroke = current_number = ''
        elif char == ']':
            prev_stroke, repeat_count = stack.pop()
            current_stroke = prev_stroke + current_stroke * int(repeat_count)
        else:
            current_stroke += char

    return current_stroke


if __name__ == '__main__':
    stroke: str = sys.stdin.readline().rstrip()
    result: str = deshifrator(stroke)
    sys.stdout.write(result)
