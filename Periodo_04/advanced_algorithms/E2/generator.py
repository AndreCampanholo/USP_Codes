import random

def main():
    n_cases = random.randint(2, 1000)
    print(n_cases)
    for _ in range(n_cases):
        n_eggs, p_max_eggs, q_max_grams = random.randint(1, 30), random.randint(1, 30), random.randint(1, 30)
        print(f"{n_eggs} {p_max_eggs} {q_max_grams}")
        for e in range(n_eggs):
            print(random.randint(1, 10), end=" ")
        print()

if __name__ == '__main__':
    main()