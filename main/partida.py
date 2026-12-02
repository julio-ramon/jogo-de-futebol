import pygame

#colisões
def colisao_personagens_lateral(x1, y1, x2, y2, x1_anterior, x2_anterior, tamanho_personagens):

    personagem1 = pygame.Rect(x1, y1, *tamanho_personagens)
    personagem2 = pygame.Rect(x2, y2, *tamanho_personagens)

    if personagem1.colliderect(personagem2):
        return x1_anterior, x2_anterior

    return x1, x2


def colisao_personagens_topo(x1, y1, x2, y2, y1_anterior, y2_anterior, tamanho_personagens):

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

def colisão_bola(x1, y1, x2, y2,x1_a, x2_a,tamanho, raio, bx, by , velocidade_x, velocidade_y):
    personagem1 = pygame.Rect(x1, y1, *tamanho)
    personagem2 = pygame.Rect(x2, y2, *tamanho)
    bola = pygame.Rect(bx - raio ,by - raio ,raio * 2,raio * 2)

   
    if personagem1.colliderect(bola) and x1 <= bola.left:
        return 8, -8

    if personagem1.colliderect(bola) and x1_a >= bola.right:
        return -8, -8

    if personagem2.colliderect(bola) and x2 <= bola.left:
        return 8, -8

    if personagem2.colliderect(bola) and x2_a >= bola.right:
        return -8, -8

    return velocidade_x , velocidade_y

def colisao_paredes(x1, y1, x2, y2, x1_anterior, x2_anterior,
                    tamanho,raio, bx , by , velocidade_x, velocidade_y, largura_tela, altura_tela):

    personagem1 = pygame.Rect(x1, y1, *tamanho)
    personagem2 = pygame.Rect(x2, y2, *tamanho)
    bola = pygame.Rect(bx - raio, by - raio, raio * 2, raio * 2)
    parede_esquerda = pygame.Rect(0, 0, 1, altura_tela)
    parede_direita = pygame.Rect(largura_tela - 1, 0, 1, altura_tela)
    teto = pygame.Rect(0, 0, largura_tela, 1)

    if personagem1.colliderect(parede_esquerda) or personagem1.right > largura_tela:
        x1 = x1_anterior
    if personagem2.colliderect(parede_esquerda) or personagem2.right > largura_tela:
        x2 = x2_anterior

    if bola.left <= 0:
        bx = raio
        velocidade_x = velocidade_x
    elif bola.right >= largura_tela:
        bx = largura_tela - raio
        velocidade_x = -velocidade_x

    if bola.top <= 0:
        by = raio
        velocidade_y = velocidade_y

    return x1, x2, bx, by, velocidade_x, velocidade_y


