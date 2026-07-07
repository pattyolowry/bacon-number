from typing import List, Optional, Tuple, Dict


# Bidirectional BFS for the shortest actor-to-actor connection.
# Instead of one search growing out from the start, we grow two searches at
# once: one forward from the start, one backward from the target. Each round we
# grow whichever side is smaller by one level. The moment the two sides touch,
# we join their halves into the full path. Touching in the middle means we look
# at far fewer nodes than a single BFS would.
#
# Nodes are integer vertex indices. The graph is bipartite (actor, movie,
# actor, movie, ...), so the path always alternates actor and movie.
# Contract: bidirectional_bfs(graph, start, target) -> (path, nodes_explored)
#   path            = list of vertex indices from start to target, or None
#   nodes_explored  = number of nodes taken off a frontier and expanded


def bidirectional_bfs(graph, start: int, target: int) -> Tuple[Optional[List[int]], int]:
    if start == target:
        return ([start], 0)

    # Each map remembers how a side reached a node (node -> parent). A node
    # being in the map also means that side has visited it. Distances let us
    # pick the shortest meeting point if the sides touch at more than one node.
    forward_parent: Dict[int, Optional[int]] = {start: None}
    backward_parent: Dict[int, Optional[int]] = {target: None}
    forward_dist: Dict[int, int] = {start: 0}
    backward_dist: Dict[int, int] = {target: 0}

    front = [start]
    back = [target]
    nodes_explored = 0

    while front and back:
        # Grow the smaller side so the two searches meet as fast as possible.
        if len(front) <= len(back):
            front, meets, expanded = _grow_level(
                graph, front, forward_parent, forward_dist, backward_parent)
        else:
            back, meets, expanded = _grow_level(
                graph, back, backward_parent, backward_dist, forward_parent)
        nodes_explored += expanded

        if meets:
            # If several nodes were touched this round, keep the one that gives
            # the shortest total path.
            best = min(meets, key=lambda n: forward_dist[n] + backward_dist[n])
            path = _build_path(best, forward_parent, backward_parent)
            return (path, nodes_explored)

    return (None, nodes_explored)


def _grow_level(graph, frontier, this_parent, this_dist, other_parent):
    # Expand every node in the current frontier by one level. Return the next
    # frontier, any nodes that the other side has also reached, and how many
    # nodes we expanded.
    next_frontier: List[int] = []
    meets: List[int] = []
    for node in frontier:
        for neighbor in graph.neighbors(node):
            if neighbor in other_parent:
                meets.append(neighbor)
            if neighbor not in this_parent:
                this_parent[neighbor] = node
                this_dist[neighbor] = this_dist[node] + 1
                next_frontier.append(neighbor)
    return (next_frontier, meets, len(frontier))


def _build_path(meet, forward_parent, backward_parent):
    # Walk from the meeting node back to the start, then forward to the target.
    left: List[int] = []
    node = meet
    while node is not None:
        left.append(node)
        node = forward_parent[node]
    left.reverse()

    right: List[int] = []
    node = backward_parent[meet]
    while node is not None:
        right.append(node)
        node = backward_parent[node]

    return left + right
