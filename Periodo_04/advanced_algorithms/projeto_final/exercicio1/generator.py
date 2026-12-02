import random
import sys


def generate(n, seed, max_energy=10000):
    random.seed(seed)
    energies = [random.randint(1, max_energy) for _ in range(n)]
    return energies


def main():
    # Usage: python3 generator.py <num_test_cases> <n1> <seed1> [<n2> <seed2> ...]
    args = sys.argv[1:]
    t = int(args[0])
    rest = args[1:]
    assert len(rest) == 2 * t

    lines = [str(t)]
    for i in range(t):
        n = int(rest[2 * i])
        seed = int(rest[2 * i + 1])
        energies = generate(n, seed)
        lines.append(str(n))
        lines.append(" ".join(map(str, energies)))

    print("\n".join(lines))


if __name__ == "__main__":
    main()
