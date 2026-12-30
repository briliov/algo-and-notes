import pytest

from platforms.yandex_contest.python.array import Node, find, delete, add


@pytest.fixture()
def data() -> Node:
    """This fixture builds a singly linked list consisting of four nodes.

    The nodes are chained in the following order: 'head' -> 'first' -> 'second' -> 'third'.
    It yields the 'head' node to the test function, providing a ready-to-use data structure.
    By default, the fixture runs on a 'function' scope. This guarantees that each test
    gets a fresh, isolated instance of the linked list, preventing side effects between tests.
    """
    node_third: Node = Node(element='third')
    node_second: Node = Node(element='second', next=node_third)
    node_first: Node = Node(element='first', next=node_second)
    head: Node = Node(element='head', next=node_first)
    return head


def test_find(data: Node):
    """Test find Node index in Nodes"""
    head: Node = data
    first: Node = find(head=head, index=1)
    assert first.element == 'first', 'First node element must be with name first'


def test_delete(data: Node):
    """Test Node delete"""
    head: Node | None = data
    head = delete(head=head, index=1)
    assert head is not None, 'Head must be exists.'
    assert find(head, 1).element != 'first', 'Node with element «First» must be not exists'


def test_add(data: Node):
    head: Node = data
    head: Node = add(head, index := 2, 'New')
    assert find(head, index)
