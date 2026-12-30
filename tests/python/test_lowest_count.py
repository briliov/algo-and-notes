import pytest

from platforms.yandex_contest.python.lowest_count import lowest_count


@pytest.fixture(params=[
        pytest.param((
            [6, 5, 4, 8],
            [2, 1, 0, 3]),
            marks=pytest.mark.basic),
        pytest.param((
            [7, 7, 7, 7],
            [0, 0, 0, 0]),
            marks=pytest.mark.basic),
        pytest.param((
            [1, 7, 3, 7, 6],
            [0, 3, 1, 3, 2]),
            marks=pytest.mark.basic),
    ]
                )
def data(request):
    numbers, result = request.param
    print('\n  Test values\n---------------')
    print(f"Numbers = {numbers}\nResult = {result}")
    yield request.param
    print('\n')


def test_result(data):
    numbers, result = data
    assert lowest_count(numbers) == result, \
        'Ответ не соответствует действительному.'
