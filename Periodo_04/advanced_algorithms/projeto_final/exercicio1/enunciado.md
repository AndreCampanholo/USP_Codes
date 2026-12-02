# Fusão a Frio (e Barata)

## Introdução

A Confraria dos Fundidores guarda, há gerações, uma forja arcana capaz de fundir dois
cristais brutos em um único cristal mais poderoso. O problema é que essa forja é
teimosa: o braço mecânico que segura os cristais só alcança posições vizinhas na
esteira onde eles chegam — não há como pular um cristal no meio do caminho para fundir
dois que estão distantes um do outro. Toda vez que dois cristais vizinhos são
fundidos, eles somam sua energia mágica (o cristal resultante ocupa, na esteira, o
lugar dos dois antigos) e esse processo consome das reservas de mana da Confraria uma
quantidade de mana exatamente igual à energia total que está sendo fundida naquele
instante.

A aprendiz Yumi foi encarregada de calcular, antes de começar o trabalho, quanto mana
será gasto no melhor dos casos — a Confraria está economizando reservas para uma
expedição no mês seguinte e não pode se dar ao luxo de gastar mais do que o
necessário. Dado que a esteira tem N cristais em fila, Yumi pode escolher livremente a
ordem em que vai fundindo pares vizinhos (cada fusão reduz a fileira em um cristal),
até restar um único cristal final contendo toda a energia da fileira original. O que
não pode mudar é a regra de adjacência: só é possível fundir dois cristais que, no
momento da fusão, estejam lado a lado na esteira.

Yumi percebeu rapidamente que a ordem das fusões importa muito para o custo total:
fundir cedo demais um trecho de muita energia tende a sair caro, porque aquela energia
acumulada será contada de novo em todas as fusões seguintes que a envolvam. Ela quer,
para cada fileira de cristais que a Confraria planeja fundir, descobrir o menor custo
total de mana possível, somando o custo de todas as fusões realizadas até sobrar um
único cristal.

Se a fileira já tiver um único cristal, nenhuma fusão é necessária e o custo total é
zero. Podem existir várias ordens de fusão diferentes que atingem esse mesmo custo
mínimo — isso não importa para o problema: o que se pede é apenas o valor do custo
mínimo, não a sequência de fusões que o alcança.

Ajude Yumi a escrever um programa que, dada a energia de cada cristal na esteira,
calcule o menor custo total de mana necessário para fundir toda a fileira em um único
cristal.

## Entrada

A entrada contém vários casos de teste. A primeira linha contém um inteiro `T`
(1 ≤ T ≤ 20), o número de casos de teste.

Cada caso de teste é descrito em duas linhas:
- A primeira linha contém um inteiro `N` (1 ≤ N ≤ 300), a quantidade de cristais na
  esteira.
- A segunda linha contém `N` inteiros `e_1 e_2 ... e_N` (1 ≤ e_i ≤ 10000), separados
  por espaço, indicando a energia mágica de cada cristal, na ordem em que aparecem na
  esteira (da esquerda para a direita).

## Saída

Para cada caso de teste, imprima uma única linha contendo um inteiro: o menor custo
total de mana necessário para fundir todos os `N` cristais da esteira em um único
cristal, fundindo sempre pares de cristais adjacentes. Se `N = 1`, imprima `0`.

## Exemplo

### Entrada
```
1
4
4 2 3 1
```

### Saída
```
20
```
