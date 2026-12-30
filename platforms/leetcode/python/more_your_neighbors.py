import sys


def main():
    """
    Пример ввода и вывода числа n, где -10^9 < n < 10^9:
    n = int(input())
    print(n)
    """
    line: str = sys.stdin.readline()
    numbers: list[int] = [int(number) for number in line.split()]
    count: int = 0
    for index, number in enumerate(numbers):
        if index + 1 == len(numbers) or index == 0:
            continue
        if number > numbers[index - 1] and number > numbers[index + 1]:
            count += 1
    print(count)


if __name__ == '__main__':
    main()
