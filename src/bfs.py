from collections import deque
from typing import Deque, Dict, List, Optional, Tuple

from graph import Graph


def bfs(graph: Graph, start: int, target: int) -> Tuple[Optional[List[int]], int]:
    if start == target:
        return ([start], 0)

    parent: Dict[int, Optional[int]] = {start: None}
    queue: Deque[int] = deque([start])
    nodes_explored: int = 0

    while queue:
        node: int = queue.popleft()
        nodes_explored += 1
        for neighbor in graph.neighbors(node):
            if neighbor not in parent:
                parent[neighbor] = node
                if neighbor == target:
                    return (_reconstruct_path(parent, target), nodes_explored)
                queue.append(neighbor)

    return (None, nodes_explored)


def _reconstruct_path(parent: Dict[int, Optional[int]], target: int) -> List[int]:
    path: List[int] = []
    node: Optional[int] = target
    while node is not None:
        path.append(node)
        node = parent[node]
    path.reverse()
    return path
