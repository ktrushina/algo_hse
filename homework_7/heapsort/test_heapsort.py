import pytest

from heapsort import heapsort


@pytest.mark.parametrize("values", [
    [], [7], [2, 1], [1, 2, 8], [4, 1, 7, 3, 2, 6],
    [-5, 2, 0, -5, -1], [3] * 16, list(range(32)),
    list(range(32, -1, -1)), list(range(100, 0, -1)) * 100,
], ids=["empty", "one", "two", "larger-right-child", "shrinking-heap",
        "negative-and-repeated", "all-equal", "ascending", "descending", "large"])
def test_sorts_original_list(values):
    arr = values.copy()
    alias = arr
    assert heapsort(arr) is alias
    assert alias == sorted(values)


def test_sift_down_leaves_sorted_suffix_intact():
    from heapsort import _sift_down

    arr = [2, 3, 4, 1, 6, 7]
    _sift_down(arr, 0, 4)
    assert arr == [4, 3, 2, 1, 6, 7]
