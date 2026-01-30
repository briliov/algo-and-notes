import sys


def counting_rhyme_recursion(applicants: list[int],
                             bars: int,
                             current_aplicant_index: int = 0) -> int:
    """Выводит число победителя"""
    # Рекурсивный случай, пока в длинне более одного элемента
    if len(applicants) != 1:
        for bar in range(1, bars + 1):
            if bar == bars:
                applicants.pop(current_aplicant_index)
            else:
                current_aplicant_index = ((current_aplicant_index + 1)
                                          % len(applicants))
        counting_rhyme_recursion(applicants, bars, current_aplicant_index)
    return applicants[0]


def counting_rhyme_cycle(applicants: list[int],
                         bars: int) -> int:
    """Выводит число победителя"""
    current_aplicant_index = 0
    while len(applicants) != 1:
        for bar in range(1, bars + 1):
            if bar == bars:
                applicants.pop(current_aplicant_index)
            else:
                current_aplicant_index = ((current_aplicant_index + 1)
                                          % len(applicants))
    return applicants[0]


# if __name__ == "__main__":
#     stroke_1: str = sys.stdin.readline().rstrip()
#     stroke_2: str = sys.stdin.readline().rstrip()

#     applicants_count: int = int(stroke_1)
#     applicants: list[int] = [number + 1 for number in range(applicants_count)]
#     bars: int = int(stroke_2)

#     winner: int = counting_rhyme_recursion(applicants, bars)

#     result: str = str(winner)
#     sys.stdout.write(str(result))

if __name__ == "__main__":
    counting_rhyme_recursion([number for number in range(1, 6)], 2)
