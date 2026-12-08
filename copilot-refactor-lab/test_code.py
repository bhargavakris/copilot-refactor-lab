import pytest

from main import bubble_sort, sum_of_squares


@pytest.mark.parametrize(
    ("values", "expected"),
    [
        ([3, 1, 2], [1, 2, 3]),
        ([1, 2, 3], [1, 2, 3]),
        ([3, 3, 1, 2, 1], [1, 1, 2, 3, 3]),
        ([], []),
    ],
)
def test_bubble_sort(values, expected):
    result = bubble_sort(values)

    assert result == expected
    assert result is values


@pytest.mark.parametrize(
    ("values", "expected"),
    [
        ([1, 2, 3], 14),
        ([0, 0, 0], 0),
        ([-2, 3], 13),
        ([], 0),
    ],
)
def test_sum_of_squares(values, expected):
    assert sum_of_squares(values) == expected


def test_sum_of_squares_accepts_an_iterable():
    assert sum_of_squares(x for x in range(4)) == 14