class Graph:
    def __init__(self, vno):
        self.vno = vno
        self.adj_list = {i: [] for i in range(vno)}

    def ad_edge(self, u, v, weight=1):
        if 0 <= u < self.vno and 0 <= v < self.vno:
            self.adj_list[u].append((v, weight))
            self.adj_list[v].append((u, weight))
        else:
            print("invalid vertex")

    def remove_edge(self, u, v):
        if 0 <= u < self.vno and 0 <= v < self.vno:
            self.adj_list[u] = [(vertex, w) for vertex, w in self.adj_list[u] if vertex != v]
            self.adj_list[v] = [(vertex, w) for vertex, w in self.adj_list[v] if vertex != u]
        else:
            print("invalid vertex")

    def has_edge(self, u, v):
        if 0 <= u < self.vno and 0 <= v < self.vno:
            return any(vertex == v for vertex, _ in self.adj_list[u])

    def print(self):
        for vertex, value in self.adj_list.items():
            print("vertex", vertex, value)



g = Graph(5)

g.ad_edge(3, 4)

print(g.has_edge(4, 3))
# g.remove_edge(3,4)
g.print()
