import random

colours = [
    "vermelho", "azul", "verde", "amarelo", "laranja", 
    "roxo", "violeta", "anil", "rosa", "marrom", 
    "preto", "branco", "cinza", "ciano", "magenta", 
    "verdepetróleo", "turquesa", "lavanda", "bordo", "coral", 
    "bege", "carvão", "cerúleo", "águamarinha", "carmesim", 
    "âmbar", "bronze", "ouro", "prata", "cobre", 
    "esmeralda", "rubi", "safira", "jade", "oliva", 
    "lima", "ameixa", "pêssego", "salmão", "caqui", 
    "malva", "acinzentado", "pervinca", "fúcsia", "ocre", 
    "siena", "sombra", "vermelhão", "cartuxo", "celadon"
]

def main():
    n_cases = random.randint(2, 5)
    print(n_cases)
    for _ in range(n_cases):
        n_colours = random.randint(3, 9)
        print(n_colours)
        for c in random.sample(range(0, 50), n_colours):
            print(colours[c], end=" ")
        print()
        n_pairs = n_colours#random.randint(1, n_colours//2)
        print(n_pairs)
        paired_samples = random.sample(range(0, 50), n_pairs*2)
        for a in range(n_pairs):
            print(f"{colours[paired_samples[a]]} {colours[paired_samples[a*2]]}")

if __name__ == '__main__':
    main()