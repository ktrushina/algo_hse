def _validate_rank(nums, k):
    if isinstance(k, bool) or not isinstance(k, int):
        raise TypeError("k должно быть целым числом")
    if not 1 <= k <= len(nums):
        raise ValueError("k должно быть от 1 до длины списка")


def _sift_down(heap, i):
    """Опускает элемент, пока меньший ребенок стоит выше него по приоритету"""
    while 2 * i + 1 < len(heap):
        child = 2 * i + 1
        right = child + 1
        if right < len(heap) and heap[right] < heap[child]:
            child = right
        if heap[i] <= heap[child]:
            break
        heap[i], heap[child] = heap[child], heap[i]
        i = child


def kth_largest(nums, k):
    """Возвращает k-е по убыванию значение с помощью собственной minheap"""
    _validate_rank(nums, k)
    heap = nums[:k]
    for i in range(k // 2 - 1, -1, -1):
        _sift_down(heap, i)

    for i in range(k, len(nums)):
        if nums[i] > heap[0]:
            # Новое число входит в k крупнейших. Убираем наименьшее из них
            heap[0] = nums[i]
            _sift_down(heap, 0)
    return heap[0]


def kth_largest_heapq(nums, k):
    """Та же идея с операциями из heapq"""
    import heapq

    _validate_rank(nums, k)
    heap = nums[:k]
    heapq.heapify(heap)
    for i in range(k, len(nums)):
        if nums[i] > heap[0]:
            heapq.heapreplace(heap, nums[i])
    return heap[0]
