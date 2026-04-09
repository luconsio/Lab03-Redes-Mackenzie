import socket
import pygame
import sys
import random # Novo: Para sortear a posição da cesta

# --- Configurações de Rede - Grupo 10 ---
IP_ESCUTA = '0.0.0.0'
PORTA = 10410 # Porta baseada no TIA 10410094

servidor = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
servidor.bind((IP_ESCUTA, PORTA))
servidor.setblocking(False)

# --- Configurações Visuais (Pygame) ---
pygame.init()
pygame.font.init() # Novo: Inicia o sistema de fontes do Pygame

LARGURA, ALTURA = 800, 600
tela = pygame.display.set_mode((LARGURA, ALTURA))
pygame.display.set_caption("Basquete Grupo 10 - Mackenzie")
relogio = pygame.time.Clock()

# Fonte para o texto "Kobe!"
fonte_impacto = pygame.font.SysFont("Arial", 48, bold=True)

# Estado dos Dados do Jogo
bola_pos = [100, 500]
bola_vel = [0, 0]
gravidade = 0.5
em_movimento = False

# Dados da Cesta
cesta_x = 700
cesta_y = 200
cesta_largura = 60
cesta_altura = 10

# Variáveis para a mensagem na tela
mostrar_mensagem = False
tempo_mensagem = 0

print(f"Servidor aguardando dados na porta {PORTA}...")

while True:
    # 1. Tratamento de Eventos
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

    # 2. Recepção de Dados (Socket UDP)
    try:
        dados, endereco = servidor.recvfrom(1024)
        forca_recebida = int(dados.decode('UTF-8'))
        
        if not em_movimento:
            # O ângulo é fixo, a força recebida dita a velocidade
            bola_vel = [forca_recebida * 0.15, -forca_recebida * 0.25]
            em_movimento = True
            print(f"Força {forca_recebida} recebida!")
    except (BlockingIOError, ValueError):
        pass

    # 3. Atualização da Física e Lógica
    if em_movimento:
        bola_pos[0] += bola_vel[0]
        bola_pos[1] += bola_vel[1]
        bola_vel[1] += gravidade
        
        # --- SISTEMA DE COLISÃO (ACERTOU A CESTA) ---
        # Cria "caixas" invisíveis ao redor da bola e da cesta para ver se batem
        rect_bola = pygame.Rect(bola_pos[0] - 15, bola_pos[1] - 15, 30, 30)
        rect_cesta = pygame.Rect(cesta_x, cesta_y, cesta_largura, cesta_altura)

        if rect_bola.colliderect(rect_cesta):
            mostrar_mensagem = True
            tempo_mensagem = pygame.time.get_ticks() # Marca a hora do acerto
            
            # Sorteia um novo local para a cesta (x entre 400 e 700, y entre 100 e 400)
            cesta_x = random.randint(400, 700)
            cesta_y = random.randint(100, 400)
            
            # Reseta a bola
            bola_pos = [100, 500]
            em_movimento = False

        # Reset se errar (sair da tela)
        elif bola_pos[1] > ALTURA or bola_pos[0] > LARGURA:
            bola_pos = [100, 500]
            em_movimento = False

    # 4. Renderização (Desenho na tela)
    tela.fill((0, 0, 0)) # Fundo preto
    
    # Desenha a Cesta e a Bola
    pygame.draw.rect(tela, (255, 0, 0), (cesta_x, cesta_y, cesta_largura, cesta_altura))
    pygame.draw.circle(tela, (255, 165, 0), (int(bola_pos[0]), int(bola_pos[1])), 15)
    
    # --- SISTEMA DE TEXTO ---
    # Mostra o "KOBE! +3" por 2 segundos (2000 milissegundos)
    if mostrar_mensagem:
        texto = fonte_impacto.render("KOBE! +3", True, (255, 215, 0)) # Cor Dourada
        tela.blit(texto, (LARGURA // 2 - 100, ALTURA // 2 - 50))
        
        if pygame.time.get_ticks() - tempo_mensagem > 2000:
            mostrar_mensagem = False
    
    pygame.display.flip()
    relogio.tick(60)