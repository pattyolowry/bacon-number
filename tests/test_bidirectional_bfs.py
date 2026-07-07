import sys
import os
import random
from collections import deque

# Make the modules in src/ importable when running from the repo root.
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))

from graph import Graph
from bidirectional_bfs import bidirectional_bfs


def build_toy_graph():
    # A small chain we can check by hand:
    #   A - M1 - B - M2 - C - M3 - D        (one connected line)
    #   E - M4 - F                          (a separate, unconnected pair)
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


def names_on_path(graph, path):
    return [graph.get_value(i).name for i in path]


def types_on_path(graph, path):
    return [graph.get_value(i).type for i in path]


def bacon_number(path):
    return (len(path) - 1) // 2


# Plain BFS used ONLY in this test file to confirm bidirectional BFS returns a
# path of the same shortest length. This is not part of the project code.
def reference_bfs(graph, start, target):
    if start == target:
        return [start]
    parent = {start: None}
    q = deque([start])
    while q:
        node = q.popleft()
        for nb in graph.neighbors(node):
            if nb not in parent:
                parent[nb] = node
                if nb == target:
                    path = []
                    n = nb
                    while n is not None:
                        path.append(n)
                        n = parent[n]
                    path.reverse()
                    return path
                q.append(nb)
    return None


def test_same_node():
    g = build_toy_graph()
    a = g.get_actor_index("A")
    path, explored = bidirectional_bfs(g, a, a)
    assert path == [a]
    assert explored == 0


def test_adjacent_actors():
    g = build_toy_graph()
    a = g.get_actor_index("A")
    b = g.get_actor_index("B")
    path, explored = bidirectional_bfs(g, a, b)
    assert path is not None
    assert path[0] == a and path[-1] == b
    assert names_on_path(g, path) == ["A", "M1", "B"]
    assert bacon_number(path) == 1


def test_two_hops():
    g = build_toy_graph()
    a = g.get_actor_index("A")
    c = g.get_actor_index("C")
    path, explored = bidirectional_bfs(g, a, c)
    assert names_on_path(g, path) == ["A", "M1", "B", "M2", "C"]
    assert bacon_number(path) == 2


def test_three_hops():
    g = build_toy_graph()
    a = g.get_actor_index("A")
    d = g.get_actor_index("D")
    path, explored = bidirectional_bfs(g, a, d)
    assert names_on_path(g, path) == ["A", "M1", "B", "M2", "C", "M3", "D"]
    assert bacon_number(path) == 3
    # The path must alternate actor and movie.
    assert types_on_path(g, path) == [
        "actor", "movie", "actor", "movie", "actor", "movie", "actor"]


def test_disconnected():
    g = build_toy_graph()
    a = g.get_actor_index("A")
    e = g.get_actor_index("E")
    path, explored = bidirectional_bfs(g, a, e)
    assert path is None
    assert explored > 0


def build_real_graph():
    import csv
    g = Graph()
    with open("./data/movie_data.csv", "r") as f:
        for row in csv.reader(f):
            year, movie, actor = row
            g.add_connection(actor, f"{movie} ({year})")
    return g


def test_real_data_smoke():
    g = build_real_graph()
    kb = g.get_actor_index("Kevin Bacon")
    th = g.get_actor_index("Tom Hanks")
    assert kb is not None and th is not None
    path, explored = bidirectional_bfs(g, kb, th)
    assert path is not None
    assert path[0] == kb and path[-1] == th
    # Bipartite graph, so a path between two actors alternates and starts and
    # ends on an actor.
    assert types_on_path(g, path)[0] == "actor"
    assert types_on_path(g, path)[-1] == "actor"
    for i, t in enumerate(types_on_path(g, path)):
        assert t == ("actor" if i % 2 == 0 else "movie")
    print("    Kevin Bacon to Tom Hanks: Bacon number =", bacon_number(path),
          "| nodes explored =", explored)
    print("    path:", " -> ".join(names_on_path(g, path)))


def test_real_data_matches_plain_bfs():
    # For many random actor pairs, bidirectional BFS must return a path of the
    # same shortest length as plain BFS (or both find no connection).
    g = build_real_graph()
    actor_ids = list(g.actor_indexes.values())
    random.seed(3530)
    checked = 0
    for _ in range(50):
        start = random.choice(actor_ids)
        target = random.choice(actor_ids)
        bi_path, _ = bidirectional_bfs(g, start, target)
        bfs_path = reference_bfs(g, start, target)
        if bfs_path is None:
            assert bi_path is None
        else:
            assert bi_path is not None
            assert len(bi_path) == len(bfs_path)
        checked += 1
    print("    checked", checked, "random pairs against plain BFS, all match")


def run_all():
    tests = [
        test_same_node,
        test_adjacent_actors,
        test_two_hops,
        test_three_hops,
        test_disconnected,
        test_real_data_smoke,
        test_real_data_matches_plain_bfs,
    ]
    failures = 0
    for t in tests:
        try:
            t()
            print("PASS", t.__name__)
        except AssertionError as e:
            failures += 1
            print("FAIL", t.__name__, "-", e)
    print()
    print("passed", len(tests) - failures, "of", len(tests))
    return failures


if __name__ == "__main__":
    sys.exit(run_all())
