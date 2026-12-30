import pytest

from platforms.yandex_contest.python.calculate_tags import solution


@pytest.fixture(params=[
        pytest.param(('32', '5702886')),
        pytest.param(('21', '28656')),
        pytest.param(('33', '9227464')),
])
def data(request):
    input_value, output_value = request.param
    yield input_value, output_value


def test_result(data):
    input_value, output_value = data
    assert solution(input_value) == output_value, \
        'Ответ не соответствует действительному.'
