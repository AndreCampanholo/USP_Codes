import sys
import heapq
import numpy as np


def min_waste(sizes, needs):
    s = min(sizes)

    # Para cada classe de resto (mod s) guarda a menor lata com esse resto;
    # restos nulos (multiplos de s) nunca ajudam, entao sao descartados.
    best_by_residue = {}
    for c in sizes:
        r = c % s
        if r == 0:
            continue
        if r not in best_by_residue or c < best_by_residue[r]:
            best_by_residue[r] = c
    coins = list(best_by_residue.items())  # (residuo, tamanho_da_lata)

    # dist[r] = menor quantidade de tinta comprada que deixa resto r (mod s).
    INF = float("inf")
    dist = [INF] * s
    dist[0] = 0
    heap = [(0, 0)]
    while heap:
        d, u = heapq.heappop(heap)
        if d > dist[u]:
            continue
        for r, c in coins:
            v = (u + r) % s
            nd = d + c
            if nd < dist[v]:
                dist[v] = nd
                heapq.heappush(heap, (nd, v))

    dist_arr = np.array(dist, dtype=np.int64)

    total = 0
    for q in needs:
        # Para cada resto, a menor soma atingivel >= q eh max(dist[r], q + (dist[r]-q) mod s).
        candidates = np.maximum(dist_arr, q + np.mod(dist_arr - q, s))
        total += int(candidates.min()) - q

    return total


def main():
    data = sys.stdin.read().split()
    idx = 0
    t = int(data[idx]); idx += 1
    out = []
    for _ in range(t):
        n, m = int(data[idx]), int(data[idx + 1]); idx += 2
        sizes = [int(x) for x in data[idx:idx + n]]; idx += n
        needs = [int(x) for x in data[idx:idx + m]]; idx += m
        out.append(str(min_waste(sizes, needs)))

    print("\n".join(out))


if __name__ == "__main__":
    main()
