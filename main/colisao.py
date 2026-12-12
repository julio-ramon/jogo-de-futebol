import pygame

def personagens_lateral(x1, y1, x2, y2, x1_anterior, x2_anterior, tamanho_personagens):

    personagem1 = pygame.Rect(x1, y1, *tamanho_personagens)
    personagem2 = pygame.Rect(x2, y2, *tamanho_personagens)

    if personagem1.colliderect(personagem2):
        return x1_anterior, x2_anterior

    return x1, x2


def personagens_topo(x1, y1, x2, y2, y1_anterior, y2_anterior, tamanho_personagens):

    sobrepoe = x1 < x2 + tamanho_personagens[0] and x1 + tamanho_personagens[0] > x2

    if (sobrepoe
        and y1 > y1_anterior
        and y1_anterior + tamanho_personagens[1] <= y2_anterior
        and y1 + tamanho_personagens[1] >= y2):
        
        y1 = y2 - tamanho_personagens[1]

    if (sobrepoe
        and y2 > y2_anterior
        and y2_anterior + tamanho_personagens[1]<= y1_anterior
        and y2 + tamanho_personagens[1] >= y1):

        y2 = y1 - tamanho_personagens[1]

    return y1, y2

def bola(x1, y1, x2, y2, tamanho, raio,
        bx, by, bx_anterior, by_anterior, velocidade_x, velocidade_y,quiques, teclas):
        
    personagem1 = pygame.Rect(x1, y1, *tamanho)
    personagem2 = pygame.Rect(x2, y2, *tamanho)

    trajetoria_bola = (bx_anterior, by_anterior), (bx, by)

    area_colisao1 = personagem1.inflate(raio * 2, raio * 2)
    area_colisao2 = personagem2.inflate(raio * 2, raio * 2)

    if area_colisao1.clipline(*trajetoria_bola):
        if bx_anterior < personagem1.centerx:
            if teclas[pygame.K_DOWN]:
                return -10, 0 ,0
            return -10, -9.3, 3
        
        if teclas[pygame.K_DOWN]:
            return 10, 0,0
        
        return 10, -9.3, 3

    if area_colisao2.clipline(*trajetoria_bola):
        if bx_anterior < personagem2.centerx:
            if teclas[pygame.K_s]:
                return -10,0,0
            return -10, -9.3, 3
        
        if teclas[pygame.K_s]:
            return 10,0,0
        return 10, -9.3, 3

    return velocidade_x, velocidade_y, quiques 

def bola_chao(by,raio,TOPO_CHAO, quiques, velocidade_bola_y):
        if by + raio >= TOPO_CHAO:
            by = TOPO_CHAO - raio
            if quiques > 0:
                velocidade_bola_y = -velocidade_bola_y * 0.67
                quiques -= 1
        return velocidade_bola_y , quiques , by

def paredes(x1, y1, x2, y2, x1_anterior, x2_anterior,
                    tamanho, raio, bx, by, velocidade_x, velocidade_y,
                    largura_tela, altura_tela):

    personagem1 = pygame.Rect(x1, y1, *tamanho)
    personagem2 = pygame.Rect(x2, y2, *tamanho)
    bola = pygame.Rect(bx - raio, by - raio, raio * 2, raio * 2)
    parede_esquerda = pygame.Rect(-1, 0, 1, altura_tela)
    parede_direita = pygame.Rect(largura_tela - 1, 0, 1, altura_tela)


    if personagem1.colliderect(parede_esquerda) or personagem1.colliderect(parede_direita):
        x1 = x1_anterior
    if personagem2.colliderect(parede_esquerda) or personagem2.colliderect(parede_direita):
        x2 = x2_anterior

    if bola.colliderect(parede_esquerda):
        bx = raio
        velocidade_x = +velocidade_x

    elif bola.colliderect(parede_direita):
        bx = largura_tela - raio
        velocidade_x = -velocidade_x


    return x1, x2, bx, by, velocidade_x, velocidade_y

def gol_marcado(bx, by, raio, gols):
    bola = pygame.Rect(bx - raio, by - raio, raio * 2, raio * 2)
    gol_esquerdo = gols[0].inflate(-10,-10)
    gol_direito = gols[1].inflate(-10,-10)

    if bola.colliderect(gol_direito):
            return (True , "gol do jogador 1")
    if bola.colliderect(gol_esquerdo):
            return (True ,"gol do jogador 2")

    return False, None

def traves(gols, bx, by, bx_anterior, by_anterior,
           velocidade_x, velocidade_y, raio, tela):
    espessura=8
    gol_esquerdo = gols[0]
    gol_direito = gols[1]

    travessao_esquerdo = pygame.Rect(
        gol_esquerdo.left, gol_esquerdo.top, gol_esquerdo.width, espessura)
    travessao_direito = pygame.Rect(
        gol_direito.left, gol_direito.top, gol_direito.width, espessura)
    frente_esquerda = pygame.Rect(
        gol_esquerdo.right, gol_esquerdo.top, espessura, gol_esquerdo.height)
    frente_direita = pygame.Rect(
        gol_direito.left - espessura, gol_direito.top,
        espessura, gol_direito.height)

    pygame.draw.rect(tela, (255, 255, 255), travessao_esquerdo)
    pygame.draw.rect(tela, (255, 255, 255), travessao_direito)
    pygame.draw.rect(tela, (255, 255, 255), frente_esquerda)
    pygame.draw.rect(tela, (255, 255, 255), frente_direita)

    bola = pygame.Rect(bx - raio, by - raio, raio * 2, raio * 2)

    if bola.colliderect(travessao_esquerdo):
        by = by_anterior
        bx = bx_anterior
        velocidade_y = -velocidade_y
        if velocidade_x <= 0:
            velocidade_x = 5
    elif bola.colliderect(travessao_direito):
        by = by_anterior
        bx = bx_anterior
        velocidade_y = -velocidade_y
        if velocidade_x >= 0:
            velocidade_x = -5

    return bx, by, velocidade_x, velocidade_y
