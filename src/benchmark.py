from typing import Callable, Dict, List, Tuple
import random
import time


# Runs a set of search algorithms over the same random actor pairs and reports
# how many nodes each one explores and how long it takes. Because it only needs
# the shared contract, search(graph, start, target) -> (path, nodes_explored),
# any algorithm that follows that contract plugs straight in.


def random_actor_pairs(graph, num_pairs: int, seed: int) -> List[Tuple[int, int]]:
    actor_ids = list(graph.actor_indexes.values())
    rng = random.Random(seed)
    return [(rng.choice(actor_ids), rng.choice(actor_ids)) for _ in range(num_pairs)]


def run_benchmark(graph, algorithms: Dict[str, Callable], num_pairs: int = 1000,
                  seed: int = 3530) -> Dict[str, Dict[str, float]]:
    # Use the same pairs for every algorithm so the comparison is fair.
    pairs = random_actor_pairs(graph, num_pairs, seed)
    results: Dict[str, Dict[str, float]] = {}
    for name, search in algorithms.items():
        total_nodes = 0
        start_time = time.perf_counter()
        for start, target in pairs:
            _, nodes_explored = search(graph, start, target)
            total_nodes += nodes_explored
        elapsed = time.perf_counter() - start_time
        results[name] = {
            "avg_nodes": total_nodes / num_pairs,
            "avg_ms": (elapsed / num_pairs) * 1000,
        }
    return results


def print_results(results: Dict[str, Dict[str, float]], num_pairs: int) -> None:
    print(f"Benchmark over {num_pairs} random actor pairs")
    print()
    print(f"{'Algorithm':<12}{'avg nodes':>12}{'avg time':>12}")
    for name, r in results.items():
        print(f"{name:<12}{r['avg_nodes']:>12.1f}{r['avg_ms']:>10.2f}ms")
    print()
    _print_bars(results)


def _print_bars(results: Dict[str, Dict[str, float]]) -> None:
    # A quick text bar chart of average nodes explored, where shorter is better.
    worst = max((r["avg_nodes"] for r in results.values()), default=0)
    if worst == 0:
        return
    for name, r in results.items():
        width = int((r["avg_nodes"] / worst) * 40)
        print(f"{name:<12}{'#' * width}")
