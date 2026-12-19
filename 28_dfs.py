def dfs_recursive(graph, start, visited=None, order=None):
    """Depth-first traversal (recursive). graph: dict {node: [neighbors]}."""
    if visited is None:
        visited, order = set(), []
    visited.add(start)
    order.append(start)
    for nb in graph[start]:
        if nb not in visited:
            dfs_recursive(graph, nb, visited, order)
    return order


def dfs_iterative(graph, start):
    """Depth-first traversal using an explicit stack."""
    visited, order, stack = set(), [], [start]
    while stack:
        node = stack.pop()
        if node in visited:
            continue
        visited.add(node)
        order.append(node)
        for nb in reversed(graph[node]):      # reversed -> same order as recursive
            if nb not in visited:
                stack.append(nb)
    return order


def has_path(graph, src, dst):
    return dst in set(dfs_iterative(graph, src))


def connected_components(graph):
    """For an undirected graph."""
    seen, comps = set(), []
    for node in graph:
        if node not in seen:
            comp = dfs_iterative(graph, node)
            seen.update(comp)
            comps.append(comp)
    return comps


if __name__ == "__main__":
    graph = {
        "A": ["B", "C"],
        "B": ["A", "D", "E"],
        "C": ["A", "F"],
        "D": ["B"],
        "E": ["B", "F"],
        "F": ["C", "E"],
    }
    print("DFS recursive from A:", dfs_recursive(graph, "A"))
    print("DFS iterative from A:", dfs_iterative(graph, "A"))
    print("Path A -> F?", has_path(graph, "A", "F"))

    two_parts = {1: [2], 2: [1], 3: [4], 4: [3], 5: []}
    print("Connected components:", connected_components(two_parts))
