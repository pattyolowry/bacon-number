import sys
import os
import csv

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "src"))

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

from graph import Graph
from bidirectional_bfs import bidirectional_bfs
from benchmark import run_benchmark

# BFS joins the comparison automatically once src/bfs.py exists.
try:
    from bfs import bfs
except ImportError:
    bfs = None

NUM_PAIRS = 1000
OUT_DIR = "resources/images"


def load_graph():
    g = Graph()
    with open("./data/movie_data.csv") as f:
        for year, movie, actor in csv.reader(f):
            g.add_connection(actor, f"{movie} ({year})")
    return g


def bar_chart(labels, values, ylabel, title, out_path):
    plt.figure(figsize=(6, 4))
    plt.bar(labels, values)
    plt.ylabel(ylabel)
    plt.title(title)
    for i, v in enumerate(values):
        plt.text(i, v, f"{v:.1f}", ha="center", va="bottom")
    plt.tight_layout()
    plt.savefig(out_path, dpi=150)
    plt.close()


def main():
    graph = load_graph()
    if bfs is not None:
        algorithms = {"BFS": bfs, "Bi-BFS": bidirectional_bfs}
    else:
        algorithms = {"Bi-BFS": bidirectional_bfs}

    results = run_benchmark(graph, algorithms, num_pairs=NUM_PAIRS)
    labels = list(results.keys())
    nodes = [results[name]["avg_nodes"] for name in labels]
    times = [results[name]["avg_ms"] for name in labels]

    bar_chart(labels, nodes, "Average nodes explored",
              f"Average nodes explored per search ({NUM_PAIRS} random pairs)",
              os.path.join(OUT_DIR, "benchmark_nodes.png"))
    bar_chart(labels, times, "Average time (ms)",
              f"Average search time ({NUM_PAIRS} random pairs)",
              os.path.join(OUT_DIR, "benchmark_time.png"))
    print("saved charts to", OUT_DIR)


if __name__ == "__main__":
    main()
