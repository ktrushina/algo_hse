def connected_components(graph):
    """Возвращает компоненты неориентированного графа как список списков"""
    adjacency = {vertex: [] for vertex in graph}
    for vertex, neighbors in graph.items():
        for neighbor in neighbors:
            # Ребро можно указать с любой стороны, даже если соседа нет в ключах
            adjacency[vertex].append(neighbor)
            adjacency.setdefault(neighbor, []).append(vertex)

    visited = set()
    components = []

    for start in adjacency:
        if start in visited:
            continue

        visited.add(start)
        component = [start]
        stack = [(start, iter(adjacency[start]))]

        while stack:
            _, neighbors = stack[-1]
            for neighbor in neighbors:
                if neighbor in visited:
                    continue

                visited.add(neighbor)
                component.append(neighbor)
                stack.append((neighbor, iter(adjacency[neighbor])))
                break
            else:
                stack.pop()

        components.append(component)

    return componentsents
