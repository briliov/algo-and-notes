import sys


def get_insert_index(numbers: list,
                     desired_number: int,) -> int:

    left_index = 0
    right_index = len(numbers)

    while left_index < right_index:

        mid_index = (left_index + right_index) // 2

        if desired_number <= numbers[mid_index]:

            right_index = mid_index - 1

            # if desired_number == numbers[mid_index]:
            #     result_index = right_index

        elif desired_number > numbers[mid_index]:

            left_index = mid_index + 1

            result_index = right_index
    else:
        return result_index


if __name__ == "__main__":
    stroke_1: str = sys.stdin.readline().rstrip()
    stroke_2: str = sys.stdin.readline().rstrip()

    numbers: list[int] = [int(number)
                          for number
                          in stroke_1.split()]
    desired_number: int = int(stroke_2)

    result_index: int = get_insert_index(numbers,
                                         desired_number)

    result = str(result_index)
    sys.stdout.write(result)
