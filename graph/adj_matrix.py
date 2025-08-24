class Graph:
    def __init__(self, vno):
        self.v_count = vno
        self.adj_metrix = [[0] * vno for e in range(vno)]

    def ad_edge(self, u, v, weight=1):
        if 0 <= u < self.v_count and 0 <= v < self.v_count:
            self.adj_metrix[u][v] = weight
            self.adj_metrix[v][u] = weight
        else:
            print("invalid vertex")

    def remove_edge(self, u, v):
        if 0 <= u < self.v_count and 0 <= v < self.v_count:
            self.adj_metrix[u][v] = 0
            self.adj_metrix[v][u] = 0
        else:
            print("invalid vertex")

    def has_edge(self, u, v):
        return self.adj_metrix[u][v] != 0
    
    def print_metrix(self):
        for e in self.adj_metrix:
            print(" ".join(map(str,e)))


g = Graph(6)
g.ad_edge(0,1)
g.ad_edge(1,2)
g.ad_edge(3,4)
g.ad_edge(4,5)
g.print_metrix()