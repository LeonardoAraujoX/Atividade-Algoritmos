"""
Problema: encontrar a rota mais rápida entre dois pontos de uma cidade
(o que fazem aplicativos de GPS e de entrega).

Algoritmo: Dijkstra com fila de prioridade (heap binário).
Complexidade: O((V + E) log V) de tempo e O(V + E) de memória.
"""
import heapq


def dijkstra(grafo, origem):
    """Calcula o menor tempo da origem até todos os pontos do mapa.

    grafo: dict {ponto: [(vizinho, minutos), ...]} com pesos não negativos.
    Retorna (dist, anterior): menores tempos e o predecessor de cada ponto.
    """
    dist = {v: float("inf") for v in grafo}
    anterior = {v: None for v in grafo}
    dist[origem] = 0
    fila = [(0, origem)]                      # (tempo acumulado, ponto)

    while fila:
        d, u = heapq.heappop(fila)            # ponto mais próximo ainda aberto
        if d > dist[u]:                       # entrada antiga na fila: ignora
            continue
        for v, peso in grafo[u]:              # relaxa cada rua que sai de u
            nova = d + peso
            if nova < dist[v]:
                dist[v] = nova
                anterior[v] = u
                heapq.heappush(fila, (nova, v))
    return dist, anterior


def reconstruir_rota(anterior, destino):
    """Segue os predecessores do destino até a origem."""
    rota = []
    while destino is not None:
        rota.append(destino)
        destino = anterior[destino]
    return rota[::-1]


def adicionar_rua(grafo, a, b, minutos, mao_dupla=True):
    grafo.setdefault(a, []).append((b, minutos))
    grafo.setdefault(b, [])
    if mao_dupla:
        grafo[b].append((a, minutos))


if __name__ == "__main__":
    # Mapa simplificado: pontos da cidade e tempo de trajeto (minutos)
    mapa = {}
    adicionar_rua(mapa, "Restaurante", "Praça", 4)
    adicionar_rua(mapa, "Restaurante", "Avenida", 2)
    adicionar_rua(mapa, "Avenida", "Praça", 1)
    adicionar_rua(mapa, "Avenida", "Hospital", 7)
    adicionar_rua(mapa, "Praça", "Escola", 5)
    adicionar_rua(mapa, "Hospital", "Escola", 3)
    adicionar_rua(mapa, "Escola", "Cliente", 2)
    adicionar_rua(mapa, "Hospital", "Cliente", 6)
    adicionar_rua(mapa, "Avenida", "Cliente", 9, mao_dupla=False)  # rua de mão única

    dist, anterior = dijkstra(mapa, "Restaurante")
    rota = reconstruir_rota(anterior, "Cliente")
    print("Rota mais rápida:", " -> ".join(rota))
    print("Tempo total:", dist["Cliente"], "minutos")
    for ponto in sorted(dist, key=dist.get):
        print(f"  {ponto:<12} {dist[ponto]:>3} min")
