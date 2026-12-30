import pytest

from platforms.yandex_contest.python.encrypted_instructions import deshifrator


@pytest.fixture(params=[
    pytest.param((
        '3[a]2[bc]',
        'aaabcbc')),
    pytest.param((
        '3[a2[c]]',
        'accaccacc')),
    pytest.param((
        '2[abc]3[cd]ef',
        'abcabccdcdcdef')),
    ]
                )
def data(request):
    stroke, result = request.param
    yield stroke, result


def test_result(data):
    stroke, result = data
    assert deshifrator(stroke) == result, \
        'Ответ не соответствует действительному.'
