from collections import deque


def bfs(graph, start):
    """Breadth-first traversal. graph: dict {node: [neighbors]}.
    Time O(V + E). Returns visit order."""
    visited = {start}
    queue = deque([start])
    order = []
    while queue:
        node = queue.popleft()
        order.append(node)
        for nb in graph[node]:
            if nb not in visited:
                visited.add(nb)
                queue.append(nb)
    return order


def bfs_shortest_path(graph, start, goal):
    """Shortest path (fewest edges) in an unweighted graph."""
    parent = {start: None}
    queue = deque([start])
    while queue:
        node = queue.popleft()
        if node == goal:
            path = []
            while node is not None:
                path.append(node)
                node = parent[node]
            return path[::-1]
        for nb in graph[node]:
            if nb not in parent:
                parent[nb] = node
                queue.append(nb)
    return None


def bfs_levels(graph, start):
    """Returns {node: distance from start}."""
    dist = {start: 0}
    queue = deque([start])
    while queue:
        node = queue.popleft()
        for nb in graph[node]:
            if nb not in dist:
                dist[nb] = dist[node] + 1
                queue.append(nb)
    return dist


if __name__ == "__main__":
    graph = {
        "A": ["B", "C"],
        "B": ["A", "D", "E"],
        "C": ["A", "F"],
        "D": ["B"],
        "E": ["B", "F"],
        "F": ["C", "E"],
    }
    print("BFS order from A:", bfs(graph, "A"))
    print("Shortest A -> F :", bfs_shortest_path(graph, "A", "F"))
    print("Levels from A   :", bfs_levels(graph, "A"))
