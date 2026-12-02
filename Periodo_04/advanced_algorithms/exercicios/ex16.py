import sys


def closest_weight(n, p, anilhas):
    limit = 2 * p  # somas acima disso sao sempre piores que nao usar nenhuma anilha (soma 0)

    # achievable eh uma bitmask: bit i ligado = soma i eh montavel com as anilhas usadas ate agora.
    achievable = 1  # bit 0 ligado (soma 0, sem anilhas)
    mask = (1 << (limit + 1)) - 1
    for w in anilhas:
        if w <= limit:
            achievable |= (achievable << w)
            achievable &= mask

    for d in range(p + 1):
        up = p + d
        if up <= limit and (achievable >> up) & 1:
            return up
        down = p - d
        if (achievable >> down) & 1:
            return down


def main():
    data = sys.stdin.read().split()
    idx = 0
    t = int(data[idx]); idx += 1
    out = []
    for _ in range(t):
        n, p = int(data[idx]), int(data[idx + 1]); idx += 2
        anilhas = [int(x) for x in data[idx:idx + n]]; idx += n
        out.append(str(closest_weight(n, p, anilhas)))

    print("\n".join(out))


if __name__ == "__main__":
    main()
