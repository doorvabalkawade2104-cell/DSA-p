from collections import defaultdict


class UndirectedGraph:
    def __init__(self):
        self.adj = defaultdict(dict)       # u -> {v: weight}

    def add_vertex(self, v):
        self.adj[v]

    def add_edge(self, u, v, weight=1):
        self.adj[u][v] = weight            # both directions
        self.adj[v][u] = weight

    def remove_edge(self, u, v):
        self.adj[u].pop(v, None)
        self.adj[v].pop(u, None)

    def remove_vertex(self, v):
        for u in list(self.adj[v]):
            self.adj[u].pop(v, None)
        self.adj.pop(v, None)

    def has_edge(self, u, v):
        return v in self.adj[u]

    def degree(self, v):
        return len(self.adj[v])

    def vertices(self):
        return list(self.adj)

    def edges(self):
        seen, result = set(), []
        for u in self.adj:
            for v, w in self.adj[u].items():
                if (v, u) not in seen:
                    seen.add((u, v))
                    result.append((u, v, w))
        return result

    def display(self):
        for u in self.adj:
            print(f"{u} -- {list(self.adj[u])}")


if __name__ == "__main__":
    g = UndirectedGraph()
    g.add_edge("A", "B")
    g.add_edge("A", "C")
    g.add_edge("B", "D")
    g.add_edge("C", "D")
    g.display()
    print("A-B?", g.has_edge("A", "B"), "| B-A?", g.has_edge("B", "A"))
    print("Degree of D:", g.degree("D"))
    print("Edges:", g.edges())
    g.remove_vertex("D")
    print("After removing D:", g.edges())
