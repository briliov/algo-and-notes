import pytest

from platforms.yandex_contest.python.list_growing import solution


@pytest.fixture(params=[
        pytest.param(('1 7 9', 'YES')),
        pytest.param(('1 9 7', 'NO')),
        pytest.param(('2 2 2', 'NO')),
])
def data(request):
    input_value, output_value = request.param
    yield input_value, output_value


def test_result(data):
    input_value, output_value = data
    assert solution(input_value) == output_value, \
        'Ответ не соответствует действительному.'
