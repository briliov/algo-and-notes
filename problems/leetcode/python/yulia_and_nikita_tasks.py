import sys


def solution(input_value: str) -> str:
    a, b = map(int, input_value.split())
    output_value: int = a + b
    return str(output_value)


def main():
    input_value: str = sys.stdin.readline()
    output_value: str = solution(input_value)
    sys.stdout.write(output_value)


if __name__ == '__main__':
    main()
