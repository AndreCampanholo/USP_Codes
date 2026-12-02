import random

def main():
    n_cases = random.randint(2, 100)
    print(n_cases)
    for _ in range(n_cases):
        plank_size = random.randint(10, 10000)
        n_prisioners = random.randint(2, plank_size//2)
        print(f"{plank_size} {n_prisioners}")
        prisioners = random.sample(range(0, plank_size), n_prisioners)
        for p in prisioners:
            print(p, end=" ")
        print()

if __name__ == '__main__':
    main()