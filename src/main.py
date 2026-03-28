import pygame
import random
import time

# Aqui importamos a lógica do nosso outro arquivo!
from algoritmo_a_estrela import buscar_caminho_a_estrela

# --- Configurações Iniciais ---
GRID_SIZE = 8
CELL_SIZE = 60
WIDTH = HEIGHT = GRID_SIZE * CELL_SIZE
START = (0, 0)
GOAL = (7, 7)

# --- Cores ---
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
GREY = (200, 200, 200)
BLUE = (50, 50, 255)
GREEN = (0, 255, 0)
RED = (255, 0, 0)
LIGHT_BLUE = (173, 216, 230)
LIGHT_GREY = (211, 211, 211)

# --- Ambiente ---
def generate_random_obstacles(num_obstacles):
    obs = set()
    while len(obs) < num_obstacles:
        x = random.randint(0, GRID_SIZE - 1)
        y = random.randint(0, GRID_SIZE - 1)
        if (x, y) != START and (x, y) != GOAL:
            obs.add((x, y))
    return list(obs)

OBSTACLES = generate_random_obstacles(15)

def draw_grid(screen, lista_aberta=[], lista_fechada=[], caminho=[]):
    screen.fill(WHITE)
    for x in range(GRID_SIZE):
        for y in range(GRID_SIZE):
            pos = (x, y)
            rect = pygame.Rect(x * CELL_SIZE, y * CELL_SIZE, CELL_SIZE, CELL_SIZE)
            color = WHITE
            
            if pos in OBSTACLES:
                color = BLACK
            elif pos in caminho:
                color = BLUE
            elif pos == START:
                color = GREEN
            elif pos == GOAL:
                color = RED
            elif pos in [no.posicao for no in lista_aberta]:
                color = LIGHT_BLUE
            elif pos in lista_fechada:
                color = LIGHT_GREY

            pygame.draw.rect(screen, color, rect)
            pygame.draw.rect(screen, GREY, rect, 1)

def process_events():
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            exit()

# --- Loop Principal ---
def main():
    pygame.init()
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption("Busca A* - Visualização")
    clock = pygame.time.Clock()

    # Callback: Essa função é passada para o algoritmo A* para que ele 
    # consiga atualizar a tela do Pygame a cada passo que ele "pensa", 
    # sem que o arquivo de lógica precise importar o Pygame.
    def atualizar_tela_busca(lista_aberta, lista_fechada):
        process_events()
        draw_grid(screen, lista_aberta, lista_fechada)
        pygame.display.flip()
        time.sleep(0.1) # Velocidade da animação da busca

    print("Iniciando busca A*...")
    
    # Chamando a função importada
    caminho_final = buscar_caminho_a_estrela(
        inicio=START, 
        objetivo=GOAL, 
        obstaculos=OBSTACLES, 
        limites_grid=GRID_SIZE, 
        callback_visualizacao=atualizar_tela_busca
    )

    if caminho_final:
        print(f"Caminho encontrado: {caminho_final}")
        pygame.display.set_caption("Agente percorrendo o caminho")
        
        for passo in caminho_final:
            process_events()
            indice_atual = caminho_final.index(passo)
            caminho_percorrido = caminho_final[:indice_atual + 1]
            
            draw_grid(screen, caminho=caminho_percorrido)
            
            # Desenha o agente
            rect_agente = pygame.Rect(passo[0] * CELL_SIZE + 10, passo[1] * CELL_SIZE + 10, CELL_SIZE - 20, CELL_SIZE - 20)
            pygame.draw.ellipse(screen, BLUE, rect_agente)
            
            pygame.display.flip()
            time.sleep(0.3) # Velocidade do agente andando
            
        print("Objetivo alcançado!")
    else:
        print("Nenhum caminho possível encontrado.")

    # Mantém a janela aberta até o usuário fechar
    while True:
        process_events()
        clock.tick(30)

if __name__ == "__main__":
    main()