def analyze_graph(graph):
    """ Возвращает (есть_цикл, цикл_или_топологический_порядок) """
    active, finished = 1, 2
    state = {}
    parent = {}
    order = []

    for start in graph:
        if start in state:
            continue
        state[start] = active
        stack = [(start, iter(graph[start]))]
        while stack:
            vertex, neighbors = stack[-1]
            for neighbor in neighbors:
                if state.get(neighbor) == active:
                    # Ребро ведет к вершине на текущем пути DFS
                    cycle = [vertex]
                    while cycle[-1] is not neighbor and cycle[-1] != neighbor:
                        cycle.append(parent[cycle[-1]])
                    cycle.reverse()
                    cycle.append(neighbor)
                    return True, cycle
                if neighbor not in state:
                    parent[neighbor] = vertex
                    state[neighbor] = active
                    stack.append((neighbor, iter(graph.get(neighbor, ()))))
                    break
            else:
                # Все исходящие рёбра проверены. Выходим из вершины
                stack.pop()
                state[vertex] = finished
                order.append(vertex)

    order.reverse()
    return False, order


if __name__ == "__main__":
    for graph in (
        {"A": ["B"], "B": ["C"], "C": ["B"]},
        {"A": ["B", "C"], "B": ["D"], "C": ["D"]},
    ):
        has_cycle, result = analyze_graph(graph)
        print("Цикл" if has_cycle else "Топологический порядок", result)
