import sys


def fibonacci(number: int) -> int:
    if number == 2 or number == 1:
        return 1
    return fibonacci(number - 1) + fibonacci(number - 2)


def solution(input_value: str) -> str:
    tasks_count: int = int(input_value)

    time: int = 0

    for task_number in range(1, tasks_count + 1):
        if task_number > 2:
            time += fibonacci(task_number)
        else:
            time += 1

    return str(time)


def main():
    input_value: str = sys.stdin.readline()
    output_value: str = solution(input_value)
    sys.stdout.write(output_value)


if __name__ == '__main__':
    main()
