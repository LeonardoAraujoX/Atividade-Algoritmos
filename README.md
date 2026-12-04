# Atividade – Algoritmos: rotas mais rápidas com Dijkstra

**Problema real:** encontrar a rota mais rápida entre dois pontos de uma cidade (como fazem os aplicativos de GPS e de entrega).
**Algoritmo:** Dijkstra com fila de prioridade (heap), um algoritmo guloso de menor caminho.
**Complexidade:** O((V + E) log V) de tempo e O(V + E) de memória.

## Arquivos

- `Atividade_Dijkstra_Rotas.pdf` – documento de 3 páginas (também em `.docx`): o problema, a solução, o trecho do algoritmo e a análise Big-O
- `dijkstra_rotas.py` – implementação completa, com o exemplo do documento

## Como executar

```
python dijkstra_rotas.py
```

Saída esperada:

```
Rota mais rápida: Restaurante -> Avenida -> Praça -> Escola -> Cliente
Tempo total: 10 minutos
```
