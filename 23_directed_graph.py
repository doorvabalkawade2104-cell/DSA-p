from collections import defaultdict


class DirectedGraph:
    def __init__(self):
        self.adj = defaultdict(dict)       # u -> {v: weight}

    def add_vertex(self, v):
        self.adj[v]

    def add_edge(self, u, v, weight=1):
        self.adj[u][v] = weight            # one direction only: u -> v
        self.adj[v]                        # make sure v exists

    def remove_edge(self, u, v):
        self.adj[u].pop(v, None)

    def remove_vertex(self, v):
        self.adj.pop(v, None)
        for u in self.adj:
            self.adj[u].pop(v, None)

    def has_edge(self, u, v):
        return v in self.adj[u]

    def out_degree(self, v):
        return len(self.adj[v])

    def in_degree(self, v):
        return sum(1 for u in self.adj if v in self.adj[u])

    def vertices(self):
        return list(self.adj)

    def edges(self):
        return [(u, v, w) for u in self.adj for v, w in self.adj[u].items()]

    def display(self):
        for u in self.adj:
            print(f"{u} -> {list(self.adj[u])}")


if __name__ == "__main__":
    g = DirectedGraph()
    g.add_edge("A", "B")
    g.add_edge("A", "C")
    g.add_edge("B", "D")
    g.add_edge("C", "D")
    g.add_edge("D", "A")
    g.display()
    print("A->B?", g.has_edge("A", "B"), "| B->A?", g.has_edge("B", "A"))
    print("In-degree D:", g.in_degree("D"), "| Out-degree A:", g.out_degree("A"))
    g.remove_edge("D", "A")
    print("Edges:", g.edges())
