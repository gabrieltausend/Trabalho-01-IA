def kruskal(cidades, arestas):
    pai = {c: c for c in cidades}

    def find(x):
        if pai[x] != x:
            pai[x] = find(pai[x])
        return pai[x]

    def union(a, b):
        pai[find(a)] = find(b)

    mst = []
    custo = 0

    for a, b, p in sorted(arestas, key=lambda x: x[2]):
        if find(a) != find(b):
            union(a, b)
            mst.append((a, b, p))
            custo += p

    return mst, custo