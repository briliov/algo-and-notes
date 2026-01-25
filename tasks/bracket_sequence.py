import sys

brackets: dict[str, str] = {
    ')': '(',
    ']': '[',
    '}': '{',
}


class Stack:

    def __init__(self):
        # Для хранения элементов в списке используем приватный атрибут.
        # На его приватность указывают два подчёркивания в имени.
        self.items = []

    def push(self, item):
        """Добавить элемент в стек."""
        self.items.append(item)

    def pop(self):
        """Взять элемент из стека."""
        return self.items.pop()

    def peek(self):
        """Посмотреть последний элемент без изъятия."""
        return self.items[-1]


def is_correct_bracket_seq(sequence: str) -> bool:
    """
    Набавляю элементы для каждого из стэков и после попарно их сравниваю
    """
    # # Проверка на чётную длинну
    if len(sequence) % 2 != 0:
        return False

    # Формирование стэка
    stack: Stack = Stack()
    # Перебор каждого элемента в последовательности, с добавлением уникальных
    # пар в СТЭК и при появлении закрывающих пар сравнении с удалением
    for value in sequence:
        # Если элемент в списке открывающихся скобок
        if value in brackets.values():
            # Добавляется новый элемент в СТЭК
            stack.push(value)
            continue
        # Если пара текущему элементу из списка равна последнему элементу из
        # СТЭКа, то элемент извлекается из СТЭКА
        elif stack.items:
            if brackets[value] == stack.peek():
                stack.pop()
                continue
        return False
        # Если элемент не в списке открывающихся скобок, а последний элемент
        # СТЭКА - это не парная скобка, то возращается False
    return True


if __name__ == "__main__":
    stroke_1: str = sys.stdin.readline().rstrip()

    result: bool = is_correct_bracket_seq(stroke_1)

    sys.stdout.write(str(result))
