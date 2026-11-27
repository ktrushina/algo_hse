import pytest

from makeheap import makeheap, makeheap_n_log_n


@pytest.mark.parametrize("build", [makeheap, makeheap_n_log_n])
@pytest.mark.parametrize("values", [
    [], [5], [2, 1], [8, 5, 2], [9, 4, 8, 2, 7, 1],
    [3, -4, 3, 0, -4], [6] * 17, list(range(31)), list(range(8192, 0, -1)),
], ids=["empty", "one", "only-left-child", "smaller-right-child",
        "incomplete-level", "negative-and-repeated", "all-equal", "already-heap", "large"])
def test_build_preserves_values_and_heap_order(build, values):
    arr = values.copy()
    assert build(arr) is arr
    assert sorted(arr) == sorted(values)
    for child in range(1, len(arr)):
        assert arr[(child - 1) // 2] <= arr[child]


def test_bottom_up_uses_linear_number_of_comparisons():
    comparisons = 0

    class CountedInt(int):
        def __lt__(self, other):
            nonlocal comparisons
            comparisons += 1
            return int.__lt__(self, other)

        def __le__(self, other):
            nonlocal comparisons
            comparisons += 1
            return int.__le__(self, other)

    n = 4096
    arr = [CountedInt(i) for i in range(n, 0, -1)]
    makeheap(arr)
    # За один уровень до двух сравнений. Сумма высот меньше n
    assert 0 < comparisons <= 2 * n
    assert arr[0] == 1
