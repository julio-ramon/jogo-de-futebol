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
