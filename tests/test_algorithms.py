
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "backend"))

from graph import Graph
from bfs import bfs
from dfs import dfs
from dijkstra import dijkstra
from prim import prim
from kruskal import kruskal


def create_test_graph():
    graph = Graph()

    for location in ["A", "B", "C", "D"]:
        graph.add_location(location)

    graph.add_road("A", "B", 4, 1)
    graph.add_road("A", "C", 2, 1)
    graph.add_road("B", "D", 5, 1)
    graph.add_road("C", "D", 3, 1)

    return graph


def test_bfs():
    graph = create_test_graph()
    assert bfs(graph.get_graph(), "A")[0] == "A"


def test_dfs():
    graph = create_test_graph()
    assert dfs(graph.get_graph(), "A")[0] == "A"


def test_dijkstra():
    graph = create_test_graph()
    result = dijkstra(graph.get_graph(), "A", "D", "distance")
    assert result is not None


def test_prim():
    graph = create_test_graph()
    assert prim(graph.get_graph()) is not None


def test_kruskal():
    graph = create_test_graph()
    assert kruskal(graph.get_graph()) is not None


if __name__ == "__main__":
    test_bfs()
    test_dfs()
    test_dijkstra()
    test_prim()
    test_kruskal()
    print("All algorithm tests passed successfully!")
