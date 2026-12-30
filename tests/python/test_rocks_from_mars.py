import pytest

from platforms.yandex_contest.python.rocks_from_mars import get_orders


@pytest.fixture(params=[
        pytest.param((
            '8 5 5 8 6 9 8 2 4 7',
            '9 8 1 1 1 5 10 8',
            5
            )),
        pytest.param((
            '8 2 4 7 8 5 5 8 6 9',
            '9 8 1 1 1 5 10 8 2 7 4 3 15',
            9
            )),
        pytest.param((
            '5 10 1 5 4 4 10 1 5 10',
            '4 4 8 5 9 6 1 7 4',
            7
            )),
]
                )
def data(request):
    stroke_2, stroke_4, result = request.param
    orders = [int(weight) for weight in stroke_2.split()]
    rocks = [int(weight) for weight in stroke_4.split()]
    yield orders, rocks, result


def test_result(data):
    orders, rocks, result = data
    assert get_orders(rocks, orders) == result, \
        'Ответ не соответствует действительному.'
