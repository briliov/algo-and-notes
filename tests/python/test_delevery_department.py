import pytest

from platforms.yandex_contest.python.delivery_department import minimal_platform_count


@pytest.fixture(params=[
        pytest.param(
            (
                [1, 2],
                3,
                1)
                     ),
        pytest.param(
            (
                [3, 2, 2, 1],
                3,
                3)
                     ),
        pytest.param(
            (
                [3, 5, 3, 4],
                5,
                4)
                     ),
        pytest.param(
            (
                [20, 30, 40, 50, 55, 70, 80],
                100,
                4)
                     ),
]
                )
def data(request):
    weights, limit, result = request.param
    print('\n  Test values\n---------------')
    print(f"Robots_Weight = {weights}\nLimit:{limit}\nResult = {result}")
    yield request.param
    print('\n')


def test_result(data):
    weights, limit, result = data
    assert minimal_platform_count(weights, limit) == result, \
        'Ответ не соответствует действительному.'
