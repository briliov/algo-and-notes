import sys


def counting_rhyme(applicants: list[int], bars: int) -> int:
    """Выводит число победителя"""
    # Формирование списка всех из победителей
    current_aplicant_index = 0
    while len(applicants) != 1:
        for bar in range(1, bars + 1):
            if bar == bars:
                applicants.pop(current_aplicant_index)
            else:
                current_aplicant_index = ((current_aplicant_index + 1)
                                          % len(applicants))
    return applicants[0]


if __name__ == "__main__":
    stroke_1: str = sys.stdin.readline().rstrip()
    stroke_2: str = sys.stdin.readline().rstrip()

    applicants_count: int = int(stroke_1)
    applicants: list[int] = [number + 1 for number in range(applicants_count)]
    bars: int = int(stroke_2)

    winner: int = counting_rhyme(applicants, bars)

    result: str = str(winner)
    sys.stdout.write(str(result))
