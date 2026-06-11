class Node:
    def __init__(self, element, next=None):
        self.element = element
        self.next = next


def find(head: Node, index: int) -> Node:
    """По индексу в последовательности возращает ноду."""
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
        previous_node: Node | None = None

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


if __name__ == "__main__":
    node_third = Node('third')
    node_second = Node('second', next=node_third)
    head_first = Node('first', next=node_second)

    node_2_5 = Node('2and5')

    for _ in range(0, 3):
        try:
            head: Node | None = delete(head_first, index=0)
        except Exception as E:
            print(E)
