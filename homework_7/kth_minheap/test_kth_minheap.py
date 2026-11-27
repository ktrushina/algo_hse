import pytest

from kth_minheap import kth_largest, kth_largest_heapq


@pytest.mark.parametrize("select", [kth_largest, kth_largest_heapq])
@pytest.mark.parametrize("nums,k,expected", [
    ([3, 2, 1, 5, 6, 4], 2, 5), ([3, 2, 3, 1, 2, 4, 5, 5, 6], 4, 4),
    ([0], 1, 0), ([-7, -2, -8], 1, -2), ([5, 1, 3], 3, 1),
    ([5, 5, 3], 2, 5), ([4] * 9, 8, 4), ([9, 8, 1, 0], 2, 8),
    (list(range(10000)), 37, 9963),
], ids=["example-1", "example-2", "one", "maximum-negative", "minimum",
        "equal-top-two", "all-equal", "skip-smaller", "repeated-replacements"])
def test_rank(select, nums, k, expected):
    original = nums.copy()
    assert select(nums, k) == expected
    assert nums == original


@pytest.mark.parametrize("select", [kth_largest, kth_largest_heapq])
@pytest.mark.parametrize("nums,k", [([], 1), ([2], 0), ([2], -1), ([2], 2)])
def test_invalid_rank(select, nums, k):
    with pytest.raises(ValueError):
        select(nums, k)


@pytest.mark.parametrize("select", [kth_largest, kth_largest_heapq])
@pytest.mark.parametrize("k", [1.5, "1", True])
def test_non_integer_rank(select, k):
    with pytest.raises(TypeError):
        select([1, 2], k)


@pytest.mark.parametrize("select", [kth_largest, kth_largest_heapq])
def test_all_ranks_on_small_inputs(select):
    from itertools import product

    for n in range(1, 6):
        for values in product((-2, 0, 3), repeat=n):
            for k, expected in enumerate(sorted(values, reverse=True), 1):
                nums = list(values)
                assert select(nums, k) == expected, (values, k)
                assert nums == list(values)


@pytest.mark.parametrize("select", [kth_largest, kth_largest_heapq])
@pytest.mark.parametrize("k,expected", [(100_000, 0), (50_000, 50_000)])
def test_large_ascending_input(select, k, expected):
    assert select(list(range(100_000)), k) == expected


@pytest.mark.parametrize("select", [kth_largest, kth_largest_heapq])
def test_comparison_budget_on_ascending_input(select):
    n = 2048
    k = n // 2
    # Запас для построения кучи и двух сравнений детей/родителя на уровень
    budget = 4 * n * k.bit_length()
    comparisons = 0

    def count():
        nonlocal comparisons
        comparisons += 1
        assert comparisons <= budget, "Слишком много сравнений на возрастающем входе"

    class CountedInt(int):
        def __lt__(self, other):
            count()
            return int.__lt__(self, other)

        def __le__(self, other):
            count()
            return int.__le__(self, other)

        def __gt__(self, other):
            count()
            return int.__gt__(self, other)

    assert select([CountedInt(i) for i in range(n)], k) == n - k
    assert comparisons > 0
