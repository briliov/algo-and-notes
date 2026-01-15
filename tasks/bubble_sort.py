
example_array = [6, 5, 3, 1, 8, 7, 2, 4]


def bubble_sort(massive: list[int]) -> list:
    """Return sorted list"""
    length: int = len(massive) - 1
    while length:
        for index in range(length):
            if massive[index] > massive[index + 1]:
                massive[index],  massive[index + 1] = (
                    massive[index + 1], massive[index])
        length -= 1
    return massive


if __name__ == "__main__":
    print(bubble_sort(example_array))
