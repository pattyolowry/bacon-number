import csv
import os
import random
import sys
from typing import Callable, List

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))

from graph import Graph
from bfs import bfs
from bidirectional_bfs import bidirectional_bfs


def build_toy_graph() -> Graph:
    g = Graph()
    g.add_connection("A", "M1")
    g.add_connection("B", "M1")
    g.add_connection("B", "M2")
    g.add_connection("C", "M2")
    g.add_connection("C", "M3")
    g.add_connection("D", "M3")
    g.add_connection("E", "M4")
    g.add_connection("F", "M4")
    return g


def build_real_graph() -> Graph:
    g = Graph()
    with open("./data/movie_data.csv", "r") as f:
        for row in csv.reader(f):
            year, movie, actor = row
            g.add_connection(actor, f"{movie} ({year})")
    return g


def names_on_path(graph: Graph, path: List[int]) -> List[str]:
    return [graph.get_value(i).name for i in path]


def types_on_path(graph: Graph, path: List[int]) -> List[str]:
    return [graph.get_value(i).type for i in path]


def bacon_number(path: List[int]) -> int:
    return (len(path) - 1) // 2


def test_same_node() -> None:
    g = build_toy_graph()
    a = g.get_actor_index("A")
    assert a is not None
    path, explored = bfs(g, a, a)
    assert path == [a]
    assert explored == 0


def test_adjacent_actors() -> None:
    g = build_toy_graph()
    a = g.get_actor_index("A")
    b = g.get_actor_index("B")
    assert a is not None and b is not None
    path, explored = bfs(g, a, b)
    assert path is not None
    assert path[0] == a and path[-1] == b
    assert names_on_path(g, path) == ["A", "M1", "B"]
    assert bacon_number(path) == 1
    assert explored > 0


def test_two_hops() -> None:
    g = build_toy_graph()
    a = g.get_actor_index("A")
    c = g.get_actor_index("C")
    assert a is not None and c is not None
    path, explored = bfs(g, a, c)
    assert path is not None
    assert names_on_path(g, path) == ["A", "M1", "B", "M2", "C"]
    assert bacon_number(path) == 2


def test_three_hops() -> None:
    g = build_toy_graph()
    a = g.get_actor_index("A")
    d = g.get_actor_index("D")
    assert a is not None and d is not None
    path, explored = bfs(g, a, d)
    assert path is not None
    assert names_on_path(g, path) == ["A", "M1", "B", "M2", "C", "M3", "D"]
    assert bacon_number(path) == 3
    assert types_on_path(g, path) == [
        "actor", "movie", "actor", "movie", "actor", "movie", "actor"]


def test_disconnected() -> None:
    g = build_toy_graph()
    a = g.get_actor_index("A")
    e = g.get_actor_index("E")
    assert a is not None and e is not None
    path, explored = bfs(g, a, e)
    assert path is None
    assert explored > 0


def test_real_data_smoke() -> None:
    g = build_real_graph()
    kb = g.get_actor_index("Kevin Bacon")
    th = g.get_actor_index("Tom Hanks")
    assert kb is not None and th is not None
    path, explored = bfs(g, kb, th)
    assert path is not None
    assert path[0] == kb and path[-1] == th
    for i, t in enumerate(types_on_path(g, path)):
        assert t == ("actor" if i % 2 == 0 else "movie")
    print("    Kevin Bacon to Tom Hanks: Bacon number =", bacon_number(path),
          "| nodes explored =", explored)
    print("    path:", " -> ".join(names_on_path(g, path)))


def test_real_data_matches_bidirectional_bfs() -> None:
    g = build_real_graph()
    actor_ids: List[int] = list(g.actor_indexes.values())
    rng = random.Random(3530)
    checked = 0
    for _ in range(50):
        start = rng.choice(actor_ids)
        target = rng.choice(actor_ids)
        bfs_path, _ = bfs(g, start, target)
        bi_path, _ = bidirectional_bfs(g, start, target)
        if bfs_path is None:
            assert bi_path is None
        else:
            assert bi_path is not None
            assert len(bfs_path) == len(bi_path)
            assert bfs_path[0] == start and bfs_path[-1] == target
        checked += 1
    print("    checked", checked, "random pairs against bidirectional BFS, all match")


def run_all() -> int:
    tests: List[Callable[[], None]] = [
        test_same_node,
        test_adjacent_actors,
        test_two_hops,
        test_three_hops,
        test_disconnected,
        test_real_data_smoke,
        test_real_data_matches_bidirectional_bfs,
    ]
    for t in tests:
        t()
        print("PASS", t.__name__)
    print()
    print("passed", len(tests), "of", len(tests))
    return 0


if __name__ == "__main__":
    sys.exit(run_all())
