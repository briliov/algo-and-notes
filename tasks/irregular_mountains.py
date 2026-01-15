import sys
from array import array


def valid_mountain_array(mountain_array: array) -> bool:
    """Returns True if mounting array is example of
    regular mounting else False"""
    if len(mountain_array) < 3:
        return False

    direction_change: bool = False
    previous_direction: str = ("up" if mountain_array[1] > mountain_array[0]
                               else "down")

    for index in range(1, len(mountain_array)):
        # Получаю текущие координаты
        current: int = mountain_array[index]
        previous: int = mountain_array[index - 1]
        pre_previous: int = mountain_array[index - 2]

        # Проверка на одну длинну
        if current == previous:
            return False

        # Выясняю текущее направление
        current_direction: str = "up" if current > previous else "down"
        previous_direction: str = "up" if previous > pre_previous else "down"

        # Если текущее направление не равно предыдущему и предыдущее ещё
        # не менялось, тогда переключаю
        if current_direction != previous_direction:
            if not direction_change:
                direction_change = True
                previous_direction = "down"
            else:
                return False
    else:
        return direction_change


if __name__ == "__main__":
    stroke_1: str = sys.stdin.readline().rstrip()

    numbers: list[int] = [int(number)
                          for number
                          in stroke_1.split()]
    mountain_array: array = array("b", numbers)

    result: bool = valid_mountain_array(mountain_array=mountain_array)

    sys.stdout.write(str(result))
