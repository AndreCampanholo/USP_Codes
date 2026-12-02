import sys


def min_fusion_cost(energies):
    n = len(energies)
    if n <= 1:
        return 0

    prefix = [0] * (n + 1)
    for i in range(n):
        prefix[i + 1] = prefix[i] + energies[i]

    def segment_sum(i, j):  # sum of energies[i..j], inclusive, 0-indexed
        return prefix[j + 1] - prefix[i]

    # dp[i][j] = min cost to fuse the contiguous run energies[i..j] into one crystal
    dp = [[0] * n for _ in range(n)]

    for length in range(2, n + 1):
        for i in range(0, n - length + 1):
            j = i + length - 1
            best = None
            seg = segment_sum(i, j)
            for k in range(i, j):
                candidate = dp[i][k] + dp[k + 1][j] + seg
                if best is None or candidate < best:
                    best = candidate
            dp[i][j] = best

    return dp[0][n - 1]


def main():
    data = sys.stdin.read().split()
    idx = 0
    t = int(data[idx]); idx += 1
    out_lines = []
    for _ in range(t):
        n = int(data[idx]); idx += 1
        energies = [int(data[idx + k]) for k in range(n)]
        idx += n
        out_lines.append(str(min_fusion_cost(energies)))
    print("\n".join(out_lines))


if __name__ == "__main__":
    main()
