from typing import List, Optional
from collections import deque
import csv
from graph import Graph
import time
from bidirectional_bfs import bidirectional_bfs
import benchmark

# Jessy's plain BFS plugs in here once it lands in src/bfs.py.
try:
    from bfs import bfs
except ImportError:
    bfs = None

BENCHMARK_PAIRS = 100



def main() -> int:
    print("Loading...", end="", flush=True)
    graph = Graph()

    # Pull data from movie_data.csv
    # Ref: https://www.geeksforgeeks.org/python/working-csv-files-python/
    with open ("./data/movie_data.csv", "r") as file:
        csvreader = csv.reader(file)
        for row in csvreader:
            year, movie, actor = row
            graph.add_connection(actor, f"{movie} ({year})")

    clear_line()
    print_title()
    print_menu_options()
    while True:
        choice = input().strip()
        match choice:
            case "1":
                find_actor_connection(graph)
                break
            case "2":
                run_benchmark(graph)
                break
            case "3":
                print()
                print("Goodbye!")
                print()
                break
            case _:
                print("Invalid selection, please try again: ", end="")
    
    return 0

def print_title() -> None:
    print()
    print("=" * 50)
    print("            Six Degrees of Kevin Bacon")
    print("=" * 50)
    print()

def print_menu_options() -> None:
    print("[1] Find connection between 2 actors")
    print()
    print("[2] Run algorithm benchmark (BFS vs Bi-directional BFS)")
    print()
    print("[3] Exit")
    print()
    print("Choose an option: ", end="")

# Ref: https://ssojet.com/special-characters/carriage-return-r-in-python#overwriting-previous-output
def clear_line() -> None:
    print("\r" + " " * 80 + "\r", end="", flush=True)

def find_actor_connection(graph: Graph) -> None:
    print()
    print("First actor: ", end="")
    while True:
        actor1 = input().strip()
        actor1 = graph.get_actor_index(actor1)
        if actor1 is not None:
            break
        print("Actor not found, please input a different name: ", end="")
    print("Second actor: ", end="")
    while True:
        actor2 = input().strip()
        actor2 = graph.get_actor_index(actor2)
        if actor2 is not None:
            break
        print("Actor not found, please input a different name: ", end="")
    print()
    print("Searching...", end="", flush=True)
    start_time = time.perf_counter()
    path, nodes_explored = bidirectional_bfs(graph, actor1, actor2)
    elapsed_ms = (time.perf_counter() - start_time) * 1000
    clear_line()
    if path is None:
        print("No connection found")
        print()
        return
    print_connection(graph, path, nodes_explored, elapsed_ms)
    return


def print_connection(graph: Graph, path: List[int], nodes_explored: int,
                     elapsed_ms: float) -> None:
    names = [graph.get_value(i).name for i in path]
    bacon = (len(path) - 1) // 2
    print("CONNECTION FOUND")
    print(f"Bacon number = {bacon}")
    print()
    chain = names[0]
    for i in range(1, len(names), 2):
        chain += f"  ->  ({names[i]})  ->  {names[i + 1]}"
    print(chain)
    print()
    print("Algorithm: Bi-BFS")
    print(f"Nodes explored: {nodes_explored}")
    print(f"Time: {elapsed_ms:.1f} ms")
    print()

def run_benchmark(graph: Graph) -> None:
    print()
    print("Running benchmark...", end="", flush=True)
    if bfs is not None:
        algorithms = {"BFS": bfs, "Bi-BFS": bidirectional_bfs}
    else:
        algorithms = {"Bi-BFS": bidirectional_bfs}
    results = benchmark.run_benchmark(graph, algorithms, num_pairs=BENCHMARK_PAIRS)
    clear_line()
    benchmark.print_results(results, BENCHMARK_PAIRS)
    return

if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        print(e)