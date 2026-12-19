class AdjacencyMatrixGraph:
    """Graph stored as a V x V matrix. Space O(V^2); edge lookup O(1)."""

    def __init__(self, num_vertices, directed=False):
        self.n = num_vertices
        self.directed = directed
        self.matrix = [[0] * num_vertices for _ in range(num_vertices)]

    def add_edge(self, u, v, weight=1):
        self.matrix[u][v] = weight
        if not self.directed:
            self.matrix[v][u] = weight

    def remove_edge(self, u, v):
        self.matrix[u][v] = 0
        if not self.directed:
            self.matrix[v][u] = 0

    def has_edge(self, u, v):
        return self.matrix[u][v] != 0

    def neighbors(self, u):
        return [v for v in range(self.n) if self.matrix[u][v] != 0]

    def display(self):
        print("    " + " ".join(str(i) for i in range(self.n)))
        for i, row in enumerate(self.matrix):
            print(f"{i} | " + " ".join(str(x) for x in row))


if __name__ == "__main__":
    print("Undirected:")
    g = AdjacencyMatrixGraph(4)
    for u, v in [(0, 1), (0, 2), (1, 3), (2, 3)]:
        g.add_edge(u, v)
    g.display()
    print("Neighbors of 0:", g.neighbors(0))

    print("\nDirected:")
    d = AdjacencyMatrixGraph(4, directed=True)
    for u, v in [(0, 1), (1, 2), (2, 3), (3, 0)]:
        d.add_edge(u, v)
    d.display()
    print("0->1?", d.has_edge(0, 1), "| 1->0?", d.has_edge(1, 0))
