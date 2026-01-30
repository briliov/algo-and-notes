import sys


def barameter_fibonachi(generation: int) -> int:
    """Возвращает количество измерений, которое может совершить поколение"""
    if generation <= 1:
        return 1
    return (barameter_fibonachi(generation-1)
            + barameter_fibonachi(generation-2))


if __name__ == "__main__":
    stroke_1: str = sys.stdin.readline().rstrip()
    generation: int = int(stroke_1)
    dimensions_number: int = barameter_fibonachi(generation=generation)
    result: str = str(dimensions_number)
    sys.stdout.write(str(result))
