import sys

"""
По прибытии на Марс грузового космического корабля робот-грузчик должен
расставить прибывшие контейнеры в определённом порядке. Контейнеры
пронумерованы вразнобой, а номера могут повторяться.


Нумерация может быть, например, такой:
# Прибыло 11 контейнеров:
2 3 1 3 2 4 6 7 9 2 19

У робота-грузчика есть инструкция, шаблон, в котором указано, в каком порядке 
должны стоять контейнеры:
2 1 4 3 9 6
Из этой инструкции следует, что сперва должны стоять все контейнеры с номером 
2 (сколько бы их ни было на борту), следом — все контейнеры с номером 1, дальше
— все контейнеры с номером 4 — и так до конца шаблона-инструкции.

Если же в грузовике окажутся контейнеры, не учтённые в инструкции, их надо 
поставить последними, в порядке возрастания.
2 3 1 3 2 4 6 7 9 2 19  # Номера контейнеров в грузовике.
2 1 4 3 9 6  # Шаблон-инструкция
2 2 2 1 4 3 3 9 6 7 19  # Результат работы робота-грузчика.

# Контейнеры 7 и 19 не были упомянуты в инструкции. 
# Они переставлены в конец результирующего массива 
# и отсортированы от меньшего к большему.
# И это правильно, так и надо.

Ваша задача — написать программу, которая:
будет принимать на вход массив для сортировки и массив-шаблон, в соответствии 
с которым должна быть выполнена сортировка;
вернёт массив, отсортированный в соответствии с шаблоном.
"""


def insertion_sort(arr: list[int]) -> list[int]:
    for index in range(1, len(arr)):
        current = arr[index]
        prev = index - 1
        while prev >= 0 and arr[prev] > current:
            arr[prev + 1] = arr[prev]
            prev -= 1
        arr[prev + 1] = current
    return arr


def get_sorted_containers(containers: list[int],
                          containers_count: int,
                          template: list[int],
                          template_len: int) -> list[int]:
    """Выводит список контейнеров отсортированных по шаблону"""
    for current_container_index in range(1, containers_count):
        current_container = containers[current_container_index]
        
        if current_container in template:

            template_prev_containers = (
                [] if (template.index(current_container) - 1) < 0
                else template[:template.index(current_container)])

            template_prev_containers.append(current_container)
            prev_container_index = current_container_index - 1
            prev_container = containers[prev_container_index]

            while (prev_container_index >= 0 and
                   prev_container not in template_prev_containers):
                containers[prev_container_index + 1] = containers[prev_container_index]
                prev_container_index -= 1
            else:
                containers[prev_container_index + 1] = current_container

        else:
            next_container_index = current_container_index + 1

            while (next_container_index < containers_count
                   and containers[next_container_index] < current_container):
                containers[current_container_index] = containers[next_container_index]
                next_container_index += 1
            else:
                containers[next_container_index-1] = current_container

    return containers


"""
В первой строке передаётся количество чисел, которые нужно отсортировать, n. 
Оно не превосходит 1500.

Во второй строке передаются n чисел, которые надо отсортировать. Значения этих 
чисел не превосходят 1000.

В третьей строке передаётся длина массива-шаблона m. Длина массива не 
превосходит 1500.

В четвёртой строке передаётся массив-шаблон, в соответствии с которым нужно 
отсортировать первый массив. Значения в этом массиве не превосходят 1000.

В первом массиве гарантированно присутствуют все числа из массива-шаблона.
"""

"""
Выведите в строку через пробел значения из первого массива, отсортированные
в соответствии с шаблоном.
"""

# if __name__ == "__main__":
#     stroke_1: str = sys.stdin.readline().rstrip()
#     stroke_2: str = sys.stdin.readline().rstrip()
#     stroke_3: str = sys.stdin.readline().rstrip()
#     stroke_4: str = sys.stdin.readline().rstrip()

#     containers_count: int = int(stroke_1)
#     containers: list[int] = [int(container) for container in stroke_2.split()]
    
#     template_len: int = int(stroke_3)
#     template: list[int] = [int(container_number)
#                            for container_number in stroke_4.split()]

#     sorted_containers: list[int] = get_sorted_containers(containers, 
#                                                          containers_count,
#                                                          template,
#                                                          template_len)

#     result = " ".join([str(container) for container in
#                        sorted_containers])

#     sys.stdout.write(str(result))

if __name__ == "__main__":

    containers: list[int] = [int(number) for number in "2 3 1 3 2 4 6 7 9 2 19".split()]
    containers_count: int = 11
    template: list[int] = [int(number) for number in "2 1 4 3 9 6".split()]
    template_len: int = 6

    sorted_containers: list[int] = get_sorted_containers(containers,
                                                         containers_count,
                                                         template,
                                                         template_len)

    print(sorted_containers)  
    # Data: 2 3 1 3 2 4 6 7 9 2 19
    # Correct: [2, 2, 2, 1, 4, 3, 3, 9, 6, 7, 19]
    # My: [2, 9, 6, 2, 3, 3, 2, 1, 4, 7, 19
    