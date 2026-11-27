def _sift_down(arr, i, end):
    """Восстанавливает maxheap. В кучу входят индексы меньше end"""
    while 2 * i + 1 < end:
        child = 2 * i + 1
        right = child + 1
        if right < end and arr[right] > arr[child]:
            child = right
        if arr[i] >= arr[child]:
            break
        arr[i], arr[child] = arr[child], arr[i]
        i = child


def heapsort(arr):
    """Сортирует исходный список по возрастанию и возвращает его"""
    n = len(arr)
    for i in range(n // 2 - 1, -1, -1):
        _sift_down(arr, i, n)

    for end in range(n - 1, 0, -1):
        # Максимум занимает своё место. Теперь куча заканчивается перед end
        arr[0], arr[end] = arr[end], arr[0]
        _sift_down(arr, 0, end)
    return arr


# тут повтор реализации из дз_6 для сравнения времени
def merge(left, right):
    """Слить два отсортированных списка"""
    result = []
    # i и j указывают на первые ещё не взятые числа в левой и правой половинах
    i = j = 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1
    # Одна половина закончилась. Остаток другой уже отсортирован
    result.extend(left[i:])
    result.extend(right[j:])
    return result


def mergesort_recursive(nums):
    # Пустой список и список из одного элемента уже отсортированы
    if len(nums) < 2:
        return nums.copy()
    mid = len(nums) // 2
    # Сначала сортируем каждую половину отдельно, затем сливаем их
    left = mergesort_recursive(nums[:mid])
    right = mergesort_recursive(nums[mid:])
    return merge(left, right)
