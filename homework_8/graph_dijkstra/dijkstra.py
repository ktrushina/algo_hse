def _push(heap, entry):
    heap.append(entry)
    i = len(heap) - 1
    # Поднимаем новую запись, пока она меньше родителя
    while i > 0:
        parent = (i - 1) // 2
        if heap[parent] <= heap[i]:
            break
        heap[parent], heap[i] = heap[i], heap[parent]
        i = parent


def _pop_min(heap):
    minimum = heap[0]
    last = heap.pop()
    if heap:
        heap[0] = last
        i = 0
        # Спускаем новый корень, выбирая меньшего из детей
        while 2 * i + 1 < len(heap):
            child = 2 * i + 1
            right = child + 1
            if right < len(heap) and heap[right] < heap[child]:
                child = right
            if heap[i] <= heap[child]:
                break
            heap[i], heap[child] = heap[child], heap[i]
            i = child
    return minimum


def dijkstra(graph, start):
    """Возвращает кратчайшие расстояния от start до всех вершин графа"""
    distances = {vertex: float("inf") for vertex in graph}
    for edges in graph.values():
        for neighbor, weight in edges:
            if not 0 <= weight < float("inf"):
                raise ValueError("Вес ребра должен быть конечным и неотрицательным")
            distances.setdefault(neighbor, float("inf"))

    if start not in distances:
        raise ValueError("Стартовая вершина отсутствует в графе")

    distances[start] = 0
    queue = [(0, 0, start)]
    order = 0
    while queue:
        distance, _, vertex = _pop_min(queue)
        if distance != distances[vertex]:
            # После улучшения пути старая запись могла остаться в куче
            continue

        for neighbor, weight in graph.get(vertex, ()):
            candidate = distance + weight
            if candidate < distances[neighbor]:
                distances[neighbor] = candidate
                # При равных расстояниях куча сравнит номера записей
                order += 1
                _push(queue, (candidate, order, neighbor))

    return distances
