import random
import ipdb

def main():
    n_cases = random.randint(0, 100)
    ipdb.set_trace()
    print(n_cases)
    for _ in range(n_cases):
        y = random.randint(1, 200)
        print(y)
        x = random.randint(0, 1)
        if x == 0:
            print("ESQUERDA")
        elif x == 1:
            print("DIREITA")
        for i in range(1, y):
            x = random.randint(0, 2)

            if x == 0:
                print("ESQUERDA")
            elif x == 1:
                print("DIREITA")
            elif x == 2:
                z = random.randint(0, i-1)
                print(f"REPETE {z}")

if __name__ == '__main__':
    main()