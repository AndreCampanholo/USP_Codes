import random

def main():
    n_cases = random.randint(2, 100)
    print(n_cases)
    for _ in range(n_cases):
        n_a = random.randint(0, 1000)
        n_c = random.randint(0, 1000)
        print(f"{n_a} {n_c}")
        adventurers = random.sample(range(0, 10000000), n_a)
        clients = random.sample(range(0, 10000000), n_c)
        for p in adventurers:
            print(p, end=" ")
        print()
        for p in clients:
            print(p, end=" ")
        print()

if __name__ == '__main__':
    main()