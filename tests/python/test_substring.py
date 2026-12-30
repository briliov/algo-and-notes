import pytest

from platforms.yandex_contest.python.substring import substring


@pytest.fixture(params=[
        pytest.param((
            "abcabcbb",
            3),
            marks=pytest.mark.basic),
        pytest.param((
            "bbbbb",
            1),
            marks=pytest.mark.basic),
        pytest.param((
            "ojodx",
            4),
            marks=pytest.mark.basic),
        pytest.param((
            "fprarfpoz",
            6),
            marks=pytest.mark.basic),
        pytest.param((
            "pwwkew",
            3),
            marks=pytest.mark.basic),
    ]
                )
def data(request):
    stroke, result = request.param
    print('\n  Test values\n---------------')
    print(f"Numbers = {stroke}\nResult = {result}")
    yield request.param
    print('\n')


def test_result(data):
    stroke, result = data
    assert substring(stroke) == result, \
        'Ответ не соответствует действительному.'
