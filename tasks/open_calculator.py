import sys


def solution(input_value_1: str, input_value_2: str) -> int:
    available: set[int] = {int(number) for number in input_value_1.split()}
    requried: set[int] = {int(number) for number in input_value_2.removesuffix("\n")}
    requried_buttons: set[int] = requried - available
    return len(requried_buttons)


def main():
    input_value_1: str = sys.stdin.readline()
    input_value_2: str = sys.stdin.readline()
    result: str = str(solution(input_value_1, input_value_2))
    sys.stdout.write(result)


if __name__ == '__main__':
    main()
