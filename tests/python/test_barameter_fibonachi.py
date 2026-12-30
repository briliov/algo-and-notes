import pytest

from platforms.yandex_contest.python.barameter_fibonachi import barameter_fibonachi


@pytest.fixture(params=[
        pytest.param((3, 3)),
        pytest.param((0, 1)),
        pytest.param((1, 1)),
        pytest.param((2, 2)),
]
                )
def data(request):
    generation, result = request.param
    print('\n  Test values\n---------------')
    print(f"Generation = {generation}\nResult = {result}")
    yield request.param
    print('\n')


def test_result(data):
    generation, result = data
    assert barameter_fibonachi(generation=generation) == result, \
        'Ответ не соответствует действительному.'
