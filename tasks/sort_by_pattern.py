import sys


def insertion_sort(arr: list[int]) -> list[int]:
    for index in range(1, len(arr)):
        current = arr[index]
        prev = index - 1
        while prev >= 0 and arr[prev] > current:
            arr[prev + 1] = arr[prev]
            prev -= 1
        arr[prev + 1] = current
    return arr


def template_insertion_sort(containers: list[int], 
                            template: list[int]) -> list[int]:
    for current_container_index in range(1, len(containers)):
        current_container = containers[current_container_index]
        current_container_template_index = template.index(current_container)
        template_prev_containers: list[int] = (
            [current_container] if (current_container_template_index - 1) < 0
            else template[0:current_container_template_index + 1])
        prev_container_index = current_container_index - 1
        prev_container = containers[prev_container_index]
        while (prev_container_index >= 0 and
                prev_container not in template_prev_containers):
            containers[prev_container_index + 1] = containers[prev_container_index]
            prev_container_index -= 1
            prev_container = containers[prev_container_index]
        else:
            containers[prev_container_index + 1] = current_container
    return containers


def get_sorted_containers(containers: list[int],
                          containers_count: int,
                          template: list[int],
                          template_len: int) -> list[int]:
    """Выводит список контейнеров отсортированных по шаблону"""
    template_containers = [container for container in containers
                           if container in template]
    not_template_containers = [container for container in containers
                               if container not in template]

    sorted_template_containers: list[int] = template_insertion_sort(
        template_containers,
        template
    )

    sorted_not_template_containers: list[int] = insertion_sort(
        not_template_containers
    )

    arr: list[int] = list()
    arr.extend(sorted_template_containers)
    arr.extend(sorted_not_template_containers)

    return arr


if __name__ == "__main__":
    stroke_1: str = sys.stdin.readline().rstrip()
    stroke_2: str = sys.stdin.readline().rstrip()
    stroke_3: str = sys.stdin.readline().rstrip()
    stroke_4: str = sys.stdin.readline().rstrip()

    containers_count: int = int(stroke_1)
    containers: list[int] = [int(container) for container in stroke_2.split()]

    template_len: int = int(stroke_3)
    template: list[int] = [int(container_number)
                           for container_number in stroke_4.split()]

    sorted_containers: list[int] = get_sorted_containers(containers,
                                                         containers_count,
                                                         template,
                                                         template_len)

    result = " ".join([str(container) for container in
                       sorted_containers])

    sys.stdout.write(str(result))
