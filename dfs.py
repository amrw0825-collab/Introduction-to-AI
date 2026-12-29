"""Depth-First Search (DFS): goes as deep as possible before backtracking."""


def dfs(graph, node, visited=None):
    """Return the nodes reachable from node, in DFS order (recursive)."""
    if visited is None:
        visited = set()

    visited.add(node)
    order = [node]

    for neighbor in graph[node]:
        if neighbor not in visited:
            order += dfs(graph, neighbor, visited)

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
    print("DFS:", " -> ".join(dfs(graph, "A")))
