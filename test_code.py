import pytest

from main import bubble_sort, sum_of_squares


@pytest.mark.parametrize(
    ("values", "expected"),
    [
        ([3, 1, 2], [1, 2, 3]),
        ([1, 2, 3], [1, 2, 3]),
        ([3, 2, 1], [1, 2, 3]),
        ([], []),
        ([5], [5]),
        ([2, -1, 2, 0], [-1, 0, 2, 2]),
    ],
)
def test_bubble_sort(values, expected):
    assert bubble_sort(values) == expected


def test_bubble_sort_sorts_in_place():
    values = [4, 2, 3, 1]

    result = bubble_sort(values)

    assert result is values
    assert values == [1, 2, 3, 4]


@pytest.mark.parametrize(
    ("values", "expected"),
    [
        ([1, 2, 3], 14),
        ([0, 0, 0], 0),
        ([-1, 2, -3], 14),
        ([], 0),
    ],
)
def test_sum_of_squares(values, expected):
    assert sum_of_squares(values) == expected
