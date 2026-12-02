# Roteiro - Video de AEX
**Algoritmos Avançados**

**Algoritmo escolhido**: Guloso

### Ideia mais normal, explicativa

Você sabe o que é um algoritmo guloso?
O algoritmo guloso é uma maneira de resolver problemas na computação na qual você sempre toma a melhor decisão no instante de tomada da decisão, sem pensar se essa é a melhor escolha a longo prazo.
Nem sempre ele gera a melhor solução possível, mas ele tende a ter um bom desempenho na maioria dos casos.
Vamos te dar um exemplo: o problema da mochila 0/1.
Imagina que você quer colocar os itens mais importantes na sua mochila, respeitando um limite de peso. Você tem um notebook, de valor 66 pontos e peso 6kg, uma camera de valor 50 pontos e peso 5kg, e um fone de valor 50 pontos e peso 5kg.
Um algoritmo guloso resolveria esse problema da seguinte forma: calcula a razão valor/peso de cada item e coloca primeiro na mochila os itens com o maior valor dessa razão. Vamo simular?
Calculando, a razão no notebook é de 11, e dos demais itens é 10. Nesse caso, o algoritmo guloso escolhe primeiro o notebook, ocupando 6kg da mochila, e atingindo 66 pontos.
Percebe que sobram 4 kg disponíveis na mochila, mas os itens que sobraram (Câmera e Fone, de 5 kg cada) são mais pesados que 4 kg. Se tirássemos o Notebook, e colocássemos no seu lugar os itens Câmera e Fone, atingiríamos um valor maior (100 pontos no total, usando os exatos 10 kg) dentro do limite do peso.
Observamos então que o algoritmo apresenta uma boa solução, mas tomar sempre a melhor decisão momentânea nem sempre é a melhor a longo prazo.

### Ideia do Bate Bola

Entrevistador: Bate bola com... Algoritmo Guloso: Algoritmo Guloso.

Entrevistador: Qual a sua filosofia de vida? Algoritmo Guloso: Fazer sempre a melhor escolha do momento, sem arrependimento caso não seja a melhor a longo prazo.

Entrevistador: Seu maior defeito? Algoritmo Guloso: Às vezes, a escolha do momento me faz perder a melhor solução no final.

Entrevistador: Sua maior qualidade? Algoritmo Guloso: Sou rápido, simples e não fico voltando atrás nas minhas decisões.

Entrevistador: Um lugar onde você sempre acerta? Algoritmo Guloso: Calculando a rota mais curta no GPS.

Entrevistador: Um lugar onde você passa vergonha? Algoritmo Guloso: Arrumando uma mochila com limite de peso.

Entrevistador: De quais algoritmos famosos você faz parte?Algoritmo Guloso: Dijkstra, Kruskal, Prim e Huffman.

Entrevistador: Um rival? Algoritmo Guloso: Programação Dinâmica. Ela pensa demais antes de agir.

Entrevistador: Uma frase que te define? Algoritmo Guloso: "Viva o hoje, sem pensar no amanhã!"