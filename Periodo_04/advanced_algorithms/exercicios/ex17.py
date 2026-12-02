import sys


def cross(o, a, b):
    return (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0])


def convex_hull(points):
    pts = sorted(set(points))
    if len(pts) == 1:
        return pts

    lower = []
    for p in pts:
        while len(lower) >= 2 and cross(lower[-2], lower[-1], p) <= 0:
            lower.pop()
        lower.append(p)

    upper = []
    for p in reversed(pts):
        while len(upper) >= 2 and cross(upper[-2], upper[-1], p) <= 0:
            upper.pop()
        upper.append(p)

    return lower[:-1] + upper[:-1]


def main():
    data = sys.stdin.buffer.read().split()
    idx = 0
    t = int(data[idx]); idx += 1
    out = []
    for case in range(1, t + 1):
        n = int(data[idx]); idx += 1
        points = []
        for _ in range(n):
            x = int(data[idx]); y = int(data[idx + 1]); idx += 2
            points.append((x, y))

        hull = convex_hull(points)

        estrelas = ",".join(f"({x},{y})" for x, y in hull)
        out.append(
            f"Caso {case}:\n"
            f"Tamanho do fecho: {len(hull)}\n"
            f"Estrelas: {estrelas}"
        )

    print("\n\n".join(out))


if __name__ == "__main__":
    main()
