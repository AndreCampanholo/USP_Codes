def solve(trem: list[int]) -> int:
    n = len(trem)
    if n == 0:
        return 0

    lis = [1] * n
    lds = [1] * n

    for i in range(n - 1, -1, -1):
        for j in range(i + 1, n):
            if trem[j] > trem[i]:
                lis[i] = max(lis[i], 1 + lis[j])

            if trem[j] < trem[i]:
                lds[i] = max(lds[i], 1 + lds[j])

    max_length = 0
    for i in range(n):
        max_length = max(max_length, lis[i] + lds[i] - 1)

    return max_length


def ex08():
    num_casos_teste = int(input())

    for _ in range(num_casos_teste):
        qtd_vagoes = int(input())
        trem = []

        for _ in range(qtd_vagoes):
            peso_vagao = int(input().strip())
            trem.append(peso_vagao)

        tamanho_trem_ordenado = solve(trem)
        print(tamanho_trem_ordenado)


if __name__ == "__main__":
    ex08()