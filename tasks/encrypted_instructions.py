# 156150924

import sys

NUMBERS = '1234567890'


def deshifrator(stroke: str) -> str:
    """Дешефрует строку заменой в в последовательности."""
    while ']' in stroke[:]:
        right_bracket_index: int = stroke.index(']')
        left_bracket_index: int = stroke[:right_bracket_index].rfind('[')

        number_start_index: int = left_bracket_index - 1
        number: str = ''
        while stroke[number_start_index] in NUMBERS and number_start_index >= 0:
            number = stroke[number_start_index] + number
            number_start_index -= 1

        new_stroke_part = int(number) * stroke[left_bracket_index+1:right_bracket_index]

        stroke = stroke[:number_start_index+1] + new_stroke_part + stroke[right_bracket_index+1:]
    return stroke


if __name__ == "__main__":
    stroke: str = sys.stdin.readline().rstrip()
    result: str = deshifrator(stroke)
    sys.stdout.write(result)
