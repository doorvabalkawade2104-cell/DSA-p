class AdjacencyListGraph:
    """Graph stored as a list of neighbor lists. Space O(V + E)."""

    def __init__(self, num_vertices, directed=False):
        self.n = num_vertices
        self.directed = directed
        self.adj = [[] for _ in range(num_vertices)]     # each entry: (neighbor, weight)

    def add_edge(self, u, v, weight=1):
        self.adj[u].append((v, weight))
        if not self.directed:
            self.adj[v].append((u, weight))

    def remove_edge(self, u, v):
        self.adj[u] = [(x, w) for x, w in self.adj[u] if x != v]
        if not self.directed:
            self.adj[v] = [(x, w) for x, w in self.adj[v] if x != u]

    def has_edge(self, u, v):
        return any(x == v for x, _ in self.adj[u])

    def neighbors(self, u):
        return [x for x, _ in self.adj[u]]

    def display(self):
        for u in range(self.n):
            print(f"{u}: {self.adj[u]}")


if __name__ == "__main__":
    print("Undirected weighted:")
    g = AdjacencyListGraph(5)
    g.add_edge(0, 1, 4)
    g.add_edge(0, 2, 1)
    g.add_edge(1, 3, 2)
    g.add_edge(2, 3, 5)
    g.add_edge(3, 4, 3)
    g.display()
    print("Neighbors of 3:", g.neighbors(3))

    print("\nDirected:")
    d = AdjacencyListGraph(3, directed=True)
    d.add_edge(0, 1)
    d.add_edge(1, 2)
    d.display()
    print("0->1?", d.has_edge(0, 1), "| 1->0?", d.has_edge(1, 0))
