import sys


def lowest_count(numbers: list[int]) -> list[int]:
    # Подготовливаем словарь с значениями.
    sorted_numbers = sorted(numbers)  # O(n)
    # Перебор сортированных ключей и добавление
    counter: list[int] = list()  # 0(1)
    for number in numbers:  # O(n)
        number_index: int = sorted_numbers.index(number)  # O(n)
        lowest_numbers_count = len(sorted_numbers[:number_index])  # O(1)
        counter.append(lowest_numbers_count)  # O(1)
    return counter


if __name__ == "__main__":
    stroke_1: str = sys.stdin.readline().rstrip()

    numbers: list[int] = [int(number) for number in stroke_1.split()]
    result: list[int] = lowest_count(numbers)
    output: str = " ".join([str(count) for count in result])

    sys.stdout.write(str(output))
