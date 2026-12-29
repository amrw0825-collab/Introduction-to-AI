"""Breadth-First Search (BFS): visits the graph level by level using a queue."""
from collections import deque


def bfs(graph, start):
    """Return the nodes reachable from start, in BFS order."""
    visited = {start}
    queue = deque([start])
    order = []

    while queue:
        node = queue.popleft()          # first in, first out
        order.append(node)
        for neighbor in graph[node]:
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(neighbor)

    return order


if __name__ == "__main__":
    graph = {
        "A": ["B", "C"],
        "B": ["D", "E"],
        "C": ["F"],
        "D": [],
        "E": ["F"],
        "F": [],
    }
    print("BFS:", " -> ".join(bfs(graph, "A")))
