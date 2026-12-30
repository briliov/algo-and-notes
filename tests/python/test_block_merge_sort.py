import pytest

from platforms.yandex_contest.python.block_merge_sort import block_merge_sort


@pytest.fixture(params=[
        pytest.param((
            '0 1 3 2',
            3
            )),
        pytest.param((
            '3 6 7 4 1 5 0 2',
            1
            )),
        pytest.param((
            '1 0 2 3 4',
            4
            )),
        pytest.param((
            '0 4 1 2 3',
            2
            )),
]
                )
def data(request):
    stroke_2, result = request.param
    arr = [int(number) for number in stroke_2.split()]
    yield arr, result


def test_result(data):
    arr, result = data
    assert block_merge_sort(arr) == result, \
        'Ответ не соответствует действительному.'
