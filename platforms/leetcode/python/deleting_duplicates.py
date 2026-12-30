import sys


def remove_duplicates(len: int,
                      massive: list[int]) -> list[int | str]:
    """Returns list without duplicates"""

    uniq: list[int] = list()
    duplicates: list[str] = list()
    result: list[str | int] = list()

    for value in massive:
        if value not in uniq:
            uniq.append(value)
        else:
            duplicates.append("_")

    result.extend(uniq)
    result.extend(duplicates)

    return result


if __name__ == "__main__":
    stroke_1: str = sys.stdin.readline().rstrip()
    stroke_2: str = sys.stdin.readline().rstrip()

    massive_len: int = int(stroke_1)
    numbers: list[int] = [int(number)
                          for number
                          in stroke_2.split()]

    new_massiv: list = remove_duplicates(massive_len,
                                         numbers)

    result = " ".join(map(str, new_massiv))
    sys.stdout.write(result)
