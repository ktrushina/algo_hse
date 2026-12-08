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

        component = []
        stack = [start]
        visited.add(start)
        while stack:
            vertex = stack.pop()
            component.append(vertex)
            for neighbor in adjacency[vertex]:
                if neighbor not in visited:
                    # Отмечаем при добавлении, чтобы не положить вершину дважды
                    visited.add(neighbor)
                    stack.append(neighbor)
        components.append(component)

    return components


if __name__ == "__main__":
    graph = {"A": ["B", "C"], "B": ["C"], "D": [], "E": ["F"]}
    for component in connected_components(graph):
        print(component)
