def makeheap_n_log_n(arr):
    """Строит minheap в исходном списке и возвращает его"""
    for i in range(1, len(arr)):
        # Слева от i уже лежит куча. Добавляем в неё следующий элемент
        while i > 0:
            parent = (i - 1) // 2
            if arr[parent] <= arr[i]:
                break
            arr[parent], arr[i] = arr[i], arr[parent]
            i = parent
    return arr


def makeheap(arr):
    """Строит minheap снизу вверх в исходном списке и возвращает его"""
    n = len(arr)
    # Листья уже являются кучами. Начинаем с последнего родителя
    for i in range(n // 2 - 1, -1, -1):
        while 2 * i + 1 < n:
            child = 2 * i + 1
            right = child + 1
            if right < n and arr[right] < arr[child]:
                child = right
            if arr[i] <= arr[child]:
                break
            arr[i], arr[child] = arr[child], arr[i]
            i = child
    return arr
