# 🌟 Implementação do Algoritmo A* (A-Estrela) 
Este repositório contém a implementação em Python do algoritmo de busca de caminhos **A*** (A-Estrela). O projeto foi desenvolvido como trabalho prático para a disciplina de Inteligência Artificial, focando em separar a lógica pura do algoritmo da sua representação visual.

<video src="./images/video_execucao.webm" autoplay loop muted width="100%">
</video>

---

## 🎯 Objetivo do Projeto

O objetivo é demonstrar o funcionamento de um dos algoritmos de *pathfinding* mais eficientes da Computação. O A* encontra o caminho mais curto entre um ponto inicial e um destino em uma grade com obstáculos, expandindo o mínimo de nós possível graças ao uso de funções heurísticas.

---

## 🧠 Como o Algoritmo Funciona (A Teoria)

O A* é classificado como uma busca heurística informada. Em cada passo, ele avalia qual é o próximo nó mais promissor para explorar. 

Imagine que você está em um labirinto e precisa encontrar a saída. O A* não testa todos os caminhos "cegamente" (como bater a cabeça na parede até achar a porta). Em vez disso, ele é um algoritmo inteligente que dá uma **"nota"** para cada quadrado do mapa antes de pisar nele.

Essa nota é calculada pela seguinte equação matemática:

$$f(n) = g(n) + h(n)$$

Onde:
* **$g(n)$ (O Custo Real):** É o "cansaço". Quantos passos o agente já deu do início até chegar naquele quadrado. Em nossa grade, cada passo custa $1$.
* **$h(n)$ (A Heurística / O Palpite):** É a intuição do algoritmo. Uma estimativa de quantos passos ainda faltam para chegar ao destino final, como se não existissem paredes no meio do caminho.
* **$f(n)$ (A Nota Final):** É o custo total. O algoritmo sempre vai priorizar dar o próximo passo no quadrado que tiver a **menor** nota final $f$.

### A Função Heurística: Distância de Manhattan

A verdadeira inteligência do A* mora em como ele calcula o palpite, ou seja, o $h(n)$. 

Como o nosso agente só pode se mover em 4 direções (Cima, Baixo, Esquerda e Direita, ou seja, sem diagonais), nós usamos um cálculo chamado **Distância de Manhattan**.

O nome vem do formato das ruas de Nova York: imagine que o agente é um táxi. Ele não pode atravessar pelo meio dos prédios em uma linha reta (diagonal); ele precisa virar as esquinas e andar pelos quarteirões. 

Para calcular isso, o algoritmo simplesmente conta a distância horizontal (eixo X) e soma com a distância vertical (eixo Y) até o objetivo final:

$$h(n) = |x_{atual} - x_{destino}| + |y_{atual} - y_{destino}|$$

![Exemplo Heurística](./images/Manhattan.jpg)

---

### 💡 Curiosidade: Se a fórmula ignora os obstáculos, como o agente não bate na parede?

A resposta está na divisão de responsabilidades entre a **bússola** e as **regras físicas** do labirinto:

1. **A Bússola Otimista ($h$):** A matemática serve apenas para atrair o foco do algoritmo para a direção correta. Ela é propositalmente "otimista" e traça uma linha imaginária ignorando barreiras.

2. **As Regras Físicas (O Código):** Antes de calcular a nota de um quadrado vizinho, o algoritmo verifica o mapa. Se o quadrado for um obstáculo (valor `1` ou cor preta), o código o ignora sumariamente. A parede nunca entra na "Lista Aberta" de caminhos possíveis.

3. **O Recálculo de Rota ($g$):** Quando a bússola manda ir para frente, mas a regra física bloqueia, o algoritmo é forçado a dar a volta pelos lados. Essa volta aumenta a quantidade de passos dados (o custo real $g$). Se a volta for muito grande, a nota total do caminho ($f$) fica ruim, forçando o A* a ser inteligente e buscar alternativas mais curtas que ele havia deixado na Lista Aberta.

---

## 🏗️ Arquitetura e Separação de Responsabilidades

Para manter o código limpo e escalável, o projeto foi dividido em dois módulos principais:

1. **`algoritmo_a_estrela.py`**: O "cérebro". Contém apenas a matemática, a lógica de busca e as estruturas de dados (como Filas de Prioridade). É totalmente agnóstico de interface gráfica.
2. **`main.py`**: A "interface". Responsável por instanciar a janela usando a biblioteca `pygame`, gerar o mapa, desenhar os quadrados na tela e chamar a lógica do A* passando as coordenadas.

---

## 🚀 Como Executar o Projeto

### Pré-requisitos
Certifique-se de ter o Python 3 instalado em sua máquina e instale a dependência do Numpy e do PyGame:

```bash
pip install numpy

pip install pygame