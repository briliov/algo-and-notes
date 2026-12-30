import pytest

from platforms.yandex_contest.python.insert_index import get_insert_index


@pytest.fixture(params=[
        pytest.param((
            (1, 3, 5, 6),
            5,
            2),
            marks=pytest.mark.basic),
        pytest.param((
            (1, 5, 10, 11),
            2,
            1),
            marks=pytest.mark.basic),
        pytest.param((
            (3, 7, 10, 20, 23),
            25,
            6),
            marks=pytest.mark.basic),
    ]
                )
def data(request):
    numbers, desired_number, result = request.param
    print('\n  Test values\n---------------')
    print(f"Numbers = {numbers}\nDesired number = {desired_number}\n\
Result = {result}")
    yield request.param
    print('\n')


def test_result(data):
    numbers, desired_number, result = data
    assert get_insert_index(numbers, desired_number) == result, \
        'Ответ не соответствует действительному.'
