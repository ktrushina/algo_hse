import pytest

from graph import connected_components


@pytest.mark.parametrize("graph,expected", [
    pytest.param({}, [], id="empty"),
    pytest.param({0: []}, [[0]], id="one-isolated"),
    pytest.param({0: [], 1: [], 2: []}, [[0], [1], [2]], id="all-isolated"),
    pytest.param({0: [1], 1: [0]}, [[0, 1]], id="symmetric-edge"),
    pytest.param({0: [], 1: [0]}, [[0, 1]], id="reverse-edge-only"),
    pytest.param({0: [1]}, [[0, 1]], id="neighbor-missing-as-key"),
    pytest.param(
        {"A": ["X"], "B": ["X"], "Z": []},
        [["A", "B", "X"], ["Z"]],
        id="neighbor-only-vertex-connects-two-keys",
    ),
    pytest.param({0: [0, 0]}, [[0]], id="self-loops"),
    pytest.param({0: [1, 1, 0], 1: [0, 0]}, [[0, 1]], id="repeated-edges"),
    pytest.param({0: [1, 2], 1: [2], 2: [0], 3: [], 4: [5]},
                 [[0, 1, 2], [3], [4, 5]], id="cycle-isolated-and-edge"),
    pytest.param({0: [1, 2], 1: [3], 2: [3], 3: []},
                 [[0, 1, 2, 3]], id="two-paths-to-same-vertex"),
    pytest.param({"a": [1], "b": []}, [["a", 1], ["b"]], id="mixed-labels"),
])
def test_components(graph, expected):
    original = {vertex: neighbors.copy() for vertex, neighbors in graph.items()}
    result = connected_components(graph)
    # frozenset сравнивает состав компонент, а длины выявляют повторы
    assert {frozenset(group) for group in result} == {
        frozenset(group) for group in expected
    }
    assert len(result) == len(expected)
    assert all(len(group) == len(set(group)) for group in result)
    assert graph == original

def test_dfs_follows_one_branch_before_returning():
    graph = {
        "A": ["B", "C"],
        "C": ["D", "E"],
        "E": ["B"],
    }

    assert connected_components(graph) == [["A", "B", "E", "C", "D"]]

def test_long_chain():
    n = 10_000
    graph = {vertex: [vertex + 1] for vertex in range(n - 1)}
    result = connected_components(graph)
    assert len(result) == 1
    assert len(result[0]) == n
    assert set(result[0]) == set(range(n))
