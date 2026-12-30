import pytest

from platforms.yandex_contest.python.irregular_mountains import valid_mountain_array


@pytest.fixture(params=[
        pytest.param((
            (2, 1, 3, 5, 8),
            False),
            marks=pytest.mark.basic),
        pytest.param((
            (3, 5, 5),
            False),
            marks=pytest.mark.basic),
        pytest.param((
            (0, 3, 2, 1),
            True),
            marks=pytest.mark.basic),
        pytest.param((
            (1, 2),
            False),
            marks=pytest.mark.basic),
        pytest.param((
            (10, 9, 8, 7),
            False),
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
    assert valid_mountain_array(numbers) == result, \
        'Ответ не соответствует действительному.'
