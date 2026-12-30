import pytest

from platforms.yandex_contest.python.counting_rhyme import counting_rhyme_recursion, counting_rhyme_cycle


@pytest.fixture(params=[
        pytest.param((
            (5, 2),
            3
            )),
        pytest.param((
            (5, 1),
            5
            )),
        pytest.param((
            (5, 6),
            4
            )),
]
                )
def fixture(request):
    data, result = request.param
    applicants_count, bar = data
    applicants = [number for number in range(1, applicants_count + 1)]
    yield applicants, bar, result


def test_cycle(fixture):
    applicants, bar, result = fixture
    assert counting_rhyme_cycle(applicants, bar) == result, \
        'Ответ не соответствует действительному.'


def test_recursion(fixture):
    applicants, bar, result = fixture
    assert counting_rhyme_recursion(applicants, bar) == result, \
        'Ответ не соответствует действительному.'
