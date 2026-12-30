import pytest

from platforms.yandex_contest.python.yulia_and_nikita_tasks import solution


@pytest.fixture(params=[
        pytest.param(('3 1', '4')),
        pytest.param(('1 2', '3')),
        pytest.param(('3 3', '6')),
])
def data(request):
    input_value, output_value = request.param
    yield input_value, output_value


def test_result(data):
    input_value, output_value = data
    assert solution(input_value) == output_value, \
        'Ответ не соответствует действительному.'
