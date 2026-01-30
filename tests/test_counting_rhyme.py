import pytest

from tasks.counting_rhyme import counting_rhyme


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
    print('\n  Test values\n---------------')
    print(f"Data = {data}\nResult = {result}")
    yield request.param
    print('\n')


def test_result(fixture):
    data, result = fixture
    applicants_count, bar = data
    applicants = [number + 1 for number in range(applicants_count)]
    assert counting_rhyme(applicants, bar) == result, \
        'Ответ не соответствует действительному.'
