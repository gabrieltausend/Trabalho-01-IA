class Grafo:
    def __init__(self):
        self.adj = {}

    def add(self, a, b, peso):
        self.adj.setdefault(a, []).append((b, peso))
        self.adj.setdefault(b, []).append((a, peso))

    def vizinhos(self, no):
        return self.adj.get(no, [])