import pygame
from partida import colisao_personagens
#tamanho da tela

LARGURA , ALTURA = 1000, 700

#cores 

AZUL = (100, 149, 237)
PRETO = (0 , 0 , 0)
VERDE = (0 ,100, 0)
VERMELHO = (100,0,0)

#constantes do jogo
FPS = 60
GRAVIDADE = 0.40
VELOCIDADE_MOVIMENTO = 5
TAMANHO_PERSONAGENS = (20 , 50)
ALTURA_DO_PULO = -10
ALTURA_DO_CHAO = 30
TOPO_CHAO = ALTURA - ALTURA_DO_CHAO
CHAO = ALTURA - TAMANHO_PERSONAGENS[1] - ALTURA_DO_CHAO


#inicialização 
pygame.init() 
tela = pygame.display.set_mode((LARGURA , ALTURA))
pygame.display.set_caption("GEOMETRY FOOTBALL")
pygame.font.SysFont("Arial",36)
relogio = pygame.time.Clock()
rodando = True

#variaveis do jogo
# bola
bola_x = LARGURA / 2
bola_y = 300
raio_bola = 15
chao_y = TOPO_CHAO
#personagens
personagem1_x , personagem1_y = LARGURA - 10 - TAMANHO_PERSONAGENS[0] , CHAO
personagem2_x , personagem2_y = 10 , CHAO
velocidade1_y = 0
velocidade2_y = 0
velocidade_bola = 3
#loop do jogo

while rodando:
    relogio.tick(FPS)
    tela.fill(AZUL)

    for evento in pygame.event.get():
        #evento para fechar o jogo
        if evento.type == pygame.QUIT:
            rodando = False

    x2_anterior = personagem2_x
    x1_anterior = personagem1_x
    y1_anterior = personagem1_y
    y2_anterior = personagem2_y

    teclas = pygame.key.get_pressed()

    #movimento personagem 1
    if teclas[pygame.K_UP]:
        if no_chao1:
            velocidade1_y = ALTURA_DO_PULO
            no_chao1 = False

    movimento1_x = (
        int(teclas[pygame.K_RIGHT]) - int(teclas[pygame.K_LEFT])
    ) * VELOCIDADE_MOVIMENTO
    personagem1_x += movimento1_x

    #movimento personagem 2 
    if teclas[pygame.K_w] :
        if no_chao2 :
            velocidade2_y = ALTURA_DO_PULO
            no_chao2 = False

    movimento2_x = (
        int(teclas[pygame.K_d]) - int(teclas[pygame.K_a])
    ) * VELOCIDADE_MOVIMENTO
    personagem2_x += movimento2_x

   # bola
    if bola_y + raio_bola < chao_y :
        bola_y += velocidade_bola
        velocidade_bola += GRAVIDADE
    else :
        bola_y = chao_y - raio_bola # encosta no chão

    personagem1_y += velocidade1_y
    velocidade1_y += GRAVIDADE
    no_chao1 = False
    
    # personagem 2 
    
    personagem2_y += velocidade2_y
    velocidade2_y += GRAVIDADE
    no_chao2 = False
    
    if personagem1_y >= CHAO:
        personagem1_y = CHAO
        velocidade1_y = 0
        no_chao1 = True

    # personagem 2
    if personagem2_y >= CHAO:
            personagem2_y = CHAO
            velocidade2_y = 0
            no_chao2 = True
    

    if (colisao_personagens(personagem1_x,personagem1_y,personagem2_x,personagem2_y, TAMANHO_PERSONAGENS)):
            personagem1_x = x1_anterior
            personagem2_x = x2_anterior
            personagem2_y = y2_anterior
            personagem1_y = y1_anterior
        
        


    pygame.draw.rect(tela,PRETO, (personagem1_x, personagem1_y, *TAMANHO_PERSONAGENS))
    pygame.draw.rect(tela,VERMELHO, (personagem2_x, personagem2_y, *TAMANHO_PERSONAGENS))
    pygame.draw.rect(tela, VERDE, (0, TOPO_CHAO, LARGURA, ALTURA_DO_CHAO))
    pygame.draw.circle(tela,(255,255,255) , (bola_x , bola_y) , raio_bola)
    pygame.draw.circle(tela, (0 , 0 , 0) , (bola_x , bola_y) , raio_bola , 2) #contorno
    pygame.display.update()
pygame.quit()


