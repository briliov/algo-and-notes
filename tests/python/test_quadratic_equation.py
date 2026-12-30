import pytest

from platforms.yandex_contest.python.quadratic_equation import solution


@pytest.fixture(params=[
        pytest.param(('1 -2 1', ['1'])),
        pytest.param(('5 0 3', [])),
        pytest.param(('6 -5 -8', ['-0.810910', '1.644243'])),
])
def data(request):
    input_value, output_value = request.param
    yield input_value, output_value


def test_result(data):
    input_value, output_value = data
    assert solution(input_value) == output_value, \
        'Ответ не соответствует действительному.'
