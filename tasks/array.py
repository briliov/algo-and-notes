class Node:
    def __init__(self, element, next=None):
        self.element = element
        self.next = next


def find(head: Node, index: int) -> Node:
    """По индексу в последовательности возращает ноду."""
    index -= 1  # Понижаю индекс до математическрй логики, потому что в запросах это ...
    if index < 0:
        raise ValueError(f'Index must be positive value, not {index}')
    current_index, current_node = 0, head
    while current_index != index:
        if not current_node.next:
            raise ValueError('Node has not next Node.')
        current_node: Node = current_node.next
        current_index += 1
    return current_node


def delete(head: Node, index: int) -> Node | None:
    """Удаляет ноду из последовательности и возращает обновлённую голову."""
    node_for_delete: Node = find(head, index)

    try:
        previous_node: Node | None = find(head, index - 1)
    except ValueError:
        previous_node = None

    if previous_node and node_for_delete.next:
        previous_node.next = node_for_delete.next
        return previous_node
    elif not previous_node and node_for_delete.next:
        return node_for_delete.next
    elif previous_node and not node_for_delete.next:
        return previous_node
    else:
        return None


def add(head: Node, previous_node_index: int, new_element) -> Node:
    """Добавляет новую ноду по индексу предыдущей и возращает обновлённую
    голову."""
    if not previous_node_index:
        new: Node = Node(new_element, head)
        return new
    else:
        previous: Node = find(head, previous_node_index)
        next: Node | None = previous.next
        new: Node = Node(new_element, next)
        previous.next = new
        return head


def show(head: Node):
    """Показывает все ноды после с начало головы."""
    current_node: Node | None = head
    nodes_values: list = [current_node.element,]
    while (current_node := current_node.next) is not None:
        nodes_values.append(current_node.element)
    return nodes_values


def get_command() -> list[int]:
    """Получение команды из ввода и вывод её в виде списка."""
    requast: str = input('Введите текущий запрос: ')  # Получаю запрос из ввода
    command: list[int] = [int(number) for number in requast.split()]  # Формирую команду
    return command


def main():
    """Обрабатывает всю логику задачи."""
    # Получаю количество запросов
    requast_numbers: int = int(input('Введите количество запросов:'))
    # Формирую голову по первому запросу
    first_command: list[int] = get_command()  # Из первого запроса получаю голову
    head: Node = Node(first_command[2])
    # Перебираю запросы
    for _ in range(requast_numbers):
        # Получаю команду
        command: list[int] = get_command()
        # Сверяю команду и получаю результат
        match command[0]:
            case 1:  # Запрос 1-типа: добавить число y после x-ого числа в списке. Если x=0, то нужно сделать число y y новым началом списка
                x: int = command[1]  # Куда вставлять
                y: int = command[2]  # Что вставлять
                head: Node | None = add(head=head, previous_node_index=x, new_element=y)
            case 2:  # Запрос 2-типа: вывод числа, который находиться на позиции x
                x: int = command[1]
                target: Node | None = find(head=head, index=x)
                print(target.element)
            case 3:  # Запрос 3-типа: удалить число, которое находится на позиции x в списке
                x: int = command[1]
                head: Node | None = delete(head=head, index=x)


"""
Проблема в том, что фактически нет новой головыб когда удаляется единственная нода.
"""


if __name__ == '__main__':
    main()
