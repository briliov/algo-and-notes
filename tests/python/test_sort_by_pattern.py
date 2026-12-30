import pytest

from platforms.yandex_contest.python.sort_by_pattern import get_sorted_containers


@pytest.fixture(params=[
        pytest.param((
            "10",
            "2 4 3 5 6 0 9 8 7 7",
            "6",
            "2 4 3 5 6 0",
            "2 4 3 5 6 0 7 7 8 9"
            )),
        pytest.param((
            "11",
            "2 3 1 3 2 4 6 7 9 2 19",
            "6",
            "2 1 4 3 9 6",
            "2 2 2 1 4 3 3 9 6 7 19"
            )),
        pytest.param((
            "11",
            "3 10 5 9 2 7 6 0 8 3 4",
            "8",
            "3 10 5 9 2 7 6 0",
            "3 3 10 5 9 2 7 6 0 4 8"
            )),
]
                )
def fixture(request):
    stroke_1, stroke_2, stroke_3, stroke_4, stroke_5 = request.param

    containers_count = int(stroke_1)
    containers = [int(container) for container in stroke_2.split()]
    template_len = int(stroke_3)
    template = [int(container_number) for container_number in stroke_4.split()]
    result = [int(container_number) for container_number in stroke_5.split()]

    yield containers_count, containers, template_len, template, result


def test_cycle(fixture):
    containers_count, containers, template_len, template, result = fixture
    assert get_sorted_containers(containers,
                                 containers_count,
                                 template,
                                 template_len) == result, \
        'Ответ не соответствует действительному.'

