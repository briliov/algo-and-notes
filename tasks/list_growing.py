import sys


def solution(input_value: str) -> str:
    numbers: list[int] = list(map(int, input_value.split()))
    for index in range(0, len(numbers) - 1):
        if numbers[index] >= numbers[index + 1]:
            return 'NO'
    return 'YES'


def main():
    input_value: str = sys.stdin.readline()
    result: str = solution(input_value)
    sys.stdout.write(result)


if __name__ == '__main__':
    main()
