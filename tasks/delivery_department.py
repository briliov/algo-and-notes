# 155733966

import sys
from array import array


def minimal_platform_count(robots_weight: list[int], limit: int) -> int:
    """Возвращает минамальное количество платформ, которое потребуется для
    перевозки роботов."""
    # Сортурую полученные список для перебора метода «Двух указателей».
    # В данном случае, сортировка позволяет подготовить данные, что
    # способствует сокращению сложности алгоритма с квардратичного до
    # линено-логорифмитического (в худшем случае).
    weights: array[int] = array('i', sorted(robots_weight))  # O(n * log n)
    # Начальное значение для количества платформ
    platform_count: int = 0  # O(1)
    # Перебор всех значений, с допустимых пар
    while len(weights) > 1:  # O(1)
        # Изъятие наибольшего веса
        right_elem: int = weights.pop(-1)  # O(1)
        # Получение ссылки на наименьший вес
        left_elem: int = weights[0]  # O(1)
        # Если сумма наибольшего веса и наименьшего веса меньше лимита, то
        # элемент можно изъять
        if right_elem + left_elem <= limit:  # O(1)
            weights.pop(0)  # O(1)
        # Добавление новой платформы
        platform_count += 1  # O(1)
    # Когда в цикле остаётся меньше одного элемента
    else:
        # Если элемент ещё есть, то он перемещается на новую платформу
        if weights:  # O(1)
            platform_count += 1  # O(1)
    # Возвращаем платформу
    return platform_count  # O(1)


if __name__ == "__main__":
    # Считываем строки черезе sys, потому что эта наибыстрейший способ
    # получения вводимых данных
    stroke_1: str = sys.stdin.readline().rstrip()  # 1 строка - веса
    stroke_2: str = sys.stdin.readline().rstrip()  # 2 строка - лимит
    # Подготовка данных для функции
    robots_weight: list[int] = [int(weight) for weight in stroke_1.split()]
    limit: int = int(stroke_2)
    # Получение результатов функции
    result: str = str(minimal_platform_count(robots_weight,
                                             limit))
    # Вывод результата через sys, потому что так быстрее
    sys.stdout.write(str(result))
