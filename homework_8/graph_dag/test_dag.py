import pytest

from dag import analyze_graph


@pytest.mark.parametrize("graph", [
    pytest.param({}, id="empty"),
    pytest.param({0: []}, id="single"),
    pytest.param({0: [], 1: []}, id="isolated"),
    pytest.param({0: [1, 2], 1: [3], 2: [3]}, id="edge-to-finished-vertex"),
    pytest.param({0: [1, 1], 2: [], 3: [4]}, id="parallel-and-disconnected"),
    pytest.param({0: [], 1: [0]}, id="edge-to-previous-component"),
    pytest.param({"start": [1], 1: ["end"]}, id="mixed-labels"),
])
def test_topological_order(graph):
    original = {vertex: neighbors.copy() for vertex, neighbors in graph.items()}
    has_cycle, order = analyze_graph(graph)
    vertices = set(graph)
    vertices.update(neighbor for neighbors in graph.values() for neighbor in neighbors)
    assert has_cycle is False
    assert len(order) == len(vertices)
    assert set(order) == vertices
    positions = {vertex: i for i, vertex in enumerate(order)}
    for vertex, neighbors in graph.items():
        for neighbor in neighbors:
            assert positions[vertex] < positions[neighbor]
    assert graph == original


@pytest.mark.parametrize("graph,cycle_vertices", [
    pytest.param({0: [0]}, {0}, id="self-loop"),
    pytest.param({0: [1], 1: [0]}, {0, 1}, id="two-vertex-cycle"),
    pytest.param({0: [1], 1: [2], 2: [3], 3: [1]}, {1, 2, 3}, id="tail-before-cycle"),
    pytest.param({0: [1], 2: [], 3: [4], 4: [5], 5: [3]},
                 {3, 4, 5}, id="cycle-in-later-component"),
])
def test_returns_directed_cycle(graph, cycle_vertices):
    has_cycle, cycle = analyze_graph(graph)
    assert has_cycle is True
    assert len(cycle) >= 2
    assert cycle[0] == cycle[-1]
    assert len(set(cycle[:-1])) == len(cycle) - 1
    assert set(cycle[:-1]) == cycle_vertices
    for first, second in zip(cycle, cycle[1:]):
        assert second in graph[first]


def test_long_chain_with_and_without_cycle():
    n = 10_000
    graph = {vertex: [vertex + 1] for vertex in range(n - 1)}
    assert analyze_graph(graph) == (False, list(range(n)))
    graph[n - 1] = [n - 2]
    assert analyze_graph(graph) == (True, [n - 2, n - 1, n - 2])


def test_self_loop_with_nan_label():
    vertex = float("nan")
    graph = {vertex: [vertex]}

    has_cycle, cycle = analyze_graph(graph)

    assert has_cycle is True
    assert len(cycle) == 2
    assert cycle[0] is vertex
    assert cycle[1] is vertex

