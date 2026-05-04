import heapq

def a_estrela(grafo, inicio, destino):
    fila = [(0, inicio)]
    dist = {inicio: 0}
    caminho = {}

    while fila:
        custo, atual = heapq.heappop(fila)

        if atual == destino:
            return reconstruir(caminho, atual), dist[atual]

        for vizinho, peso in grafo.vizinhos(atual):
            novo = dist[atual] + peso

            if vizinho not in dist or novo < dist[vizinho]:
                dist[vizinho] = novo
                heapq.heappush(fila, (novo, vizinho))
                caminho[vizinho] = atual

    return None, 0

def reconstruir(caminho, atual):
    total = [atual]
    while atual in caminho:
        atual = caminho[atual]
        total.append(atual)
    return list(reversed(total))