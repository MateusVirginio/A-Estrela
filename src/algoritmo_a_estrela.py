import heapq

class No:
    def __init__(self, posicao, pai=None):
        self.posicao = posicao
        self.pai = pai
        self.g = 0 # Custo do início até o nó atual
        self.h = 0 # Heurística (estimativa até o destino)
        self.f = 0 # Custo total (g + h)

    def __lt__(self, outro):
        # Ensina a fila de prioridade a ordenar pelo menor custo 'f'
        return self.f < outro.f

def heuristica_manhattan(pos_atual, pos_objetivo):
    return abs(pos_atual[0] - pos_objetivo[0]) + abs(pos_atual[1] - pos_objetivo[1])

def buscar_caminho_a_estrela(inicio, objetivo, obstaculos, limites_grid, callback_visualizacao=None):
    """
    Algoritmo A* puro. 
    A função 'callback_visualizacao' permite atualizar a interface gráfica a cada passo, 
    sem que o algoritmo precise saber que o Pygame existe.
    """
    no_inicio = No(inicio)
    no_fim = No(objetivo)

    lista_aberta = []   # Fila de prioridade (nós a explorar)
    lista_fechada = set() # Nós já explorados
    
    heapq.heappush(lista_aberta, no_inicio)
    movimentos = [(0, -1), (0, 1), (-1, 0), (1, 0)] # Cima, Baixo, Esquerda, Direita

    while lista_aberta:
        # 1. Pega o nó com a maior promessa (menor custo f)
        no_atual = heapq.heappop(lista_aberta)

        # Se houver uma função de interface gráfica, chama ela para desenhar o frame atual
        if callback_visualizacao:
            callback_visualizacao(lista_aberta, lista_fechada)

        # 2. Condição de parada: Chegamos ao destino?
        if no_atual.posicao == no_fim.posicao:
            caminho = []
            while no_atual:
                caminho.append(no_atual.posicao)
                no_atual = no_atual.pai
            return caminho[::-1] # Retorna do início ao fim

        # 3. Marca o nó atual como explorado
        lista_fechada.add(no_atual.posicao)

        # 4. Analisa os vizinhos (expansão)
        for mov in movimentos:
            pos_vizinho = (no_atual.posicao[0] + mov[0], no_atual.posicao[1] + mov[1])

            # Ignora se sair do mapa, se for obstáculo ou se já foi explorado
            if (pos_vizinho[0] < 0 or pos_vizinho[0] >= limites_grid or 
                pos_vizinho[1] < 0 or pos_vizinho[1] >= limites_grid):
                continue
            if pos_vizinho in obstaculos or pos_vizinho in lista_fechada:
                continue

            no_vizinho = No(pos_vizinho, no_atual)
            no_vizinho.g = no_atual.g + 1
            no_vizinho.h = heuristica_manhattan(no_vizinho.posicao, no_fim.posicao)
            no_vizinho.f = no_vizinho.g + no_vizinho.h

            # Ignora se o vizinho já está na lista aberta com um caminho melhor
            if any(no.posicao == pos_vizinho and no.f <= no_vizinho.f for no in lista_aberta):
                continue

            heapq.heappush(lista_aberta, no_vizinho)

    return None # Retorna vazio se estiver preso