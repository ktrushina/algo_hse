import pytest

from dijkstra import dijkstra


INF = float("inf")


@pytest.mark.parametrize("graph,start,expected", [
    pytest.param({"A": []}, "A", {"A": 0}, id="single"),
    pytest.param({"A": [("B", 3)]}, "A", {"A": 0, "B": 3}, id="neighbor-only"),
    pytest.param({"A": [("B", 3)]}, "B", {"A": INF, "B": 0}, id="directed"),
    pytest.param({"A": [("B", 2)], "B": [("A", 2)]}, "B",
                 {"A": 2, "B": 0}, id="undirected-as-two-arcs"),
    pytest.param({"A": [("B", 9), ("C", 2)], "C": [("B", 1)],
                  "B": [("D", 4)], "E": []}, "A",
                 {"A": 0, "B": 3, "C": 2, "D": 7, "E": INF}, id="later-improvement"),
    pytest.param(
        {"A": [("B", 1.0), ("C", 0.25)], "C": [("B", 0.5)]},
        "A",
        {"A": 0, "B": 0.75, "C": 0.25},
        id="fractional-weights-improve-direct-path",
    ),
    pytest.param({0: [(0, 0), (1, 0)], 1: [(0, 0), (2, 0)]}, 0,
                 {0: 0, 1: 0, 2: 0}, id="zero-weight-cycle"),
    pytest.param({"A": [("B", 8), ("B", 2), ("B", 6)]}, "A",
                 {"A": 0, "B": 2}, id="parallel-edges"),
    pytest.param({"A": [(1, 1), ("B", 1)]}, "A",
                 {"A": 0, 1: 1, "B": 1}, id="tied-distances-mixed-labels"),
])
def test_distances(graph, start, expected):
    original = {vertex: edges.copy() for vertex, edges in graph.items()}
    assert dijkstra(graph, start) == expected
    assert graph == original


@pytest.mark.parametrize("graph", [{}, {0: []}])
def test_missing_start(graph):
    with pytest.raises(ValueError, match="Стартовая"):
        dijkstra(graph, 1)


@pytest.mark.parametrize("weight", [-1, float("nan"), INF])
def test_invalid_weight_even_on_unreachable_edge(weight):
    with pytest.raises(ValueError, match="Вес ребра"):
        dijkstra({0: [], 1: [(2, weight)]}, 0)


def test_long_chain():
    n = 10_000
    graph = {vertex: [(vertex + 1, 1)] for vertex in range(n - 1)}
    assert dijkstra(graph, 0) == {vertex: vertex for vertex in range(n)}


def test_heap_push_and_pop_in_order():
    from dijkstra import _pop_min, _push

    heap = []
    entries = [(8, 0, "A"), (6, 1, "B"), (2, 2, 1), (2, 3, "C"), (1, 4, "D")]
    for entry in entries:
        _push(heap, entry)
    assert [_pop_min(heap) for _ in entries] == sorted(entries)
    assert heap == []
    _push(heap, entries[0])
    assert _pop_min(heap) == entries[0]
    assert heap == []
