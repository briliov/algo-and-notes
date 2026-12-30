import pytest

from platforms.yandex_contest.python.open_calculator import solution


@pytest.fixture(params=[
        pytest.param(('1 2 3', '1123', 0)),
        pytest.param(('1 2 3', '1001', 1)),
        pytest.param(('5 7 3', '123', 2)),
])
def data(request):
    input_value_1, input_value_2, output_value = request.param
    yield input_value_1, input_value_2, output_value


def test_result(data):
    input_value_1, input_value_2, output_value = data
    assert solution(input_value_1, input_value_2) == output_value, \
        'Ответ не соответствует действительному.'
