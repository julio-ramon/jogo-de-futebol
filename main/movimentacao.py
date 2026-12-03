import pygame
# jogador 1
def pulo_p1(teclas, velocidade_y, no_chao, altura_do_pulo):
    if teclas[pygame.K_UP] and no_chao:
        return altura_do_pulo, False
    return velocidade_y, no_chao


def movimento_p1(teclas, velocidade_movimento):
    return (int(teclas[pygame.K_RIGHT]) - int(teclas[pygame.K_LEFT])) * velocidade_movimento


# jogador 2
def pulo_p2(teclas, velocidade_y, no_chao, altura_do_pulo):
    if teclas[pygame.K_w] and no_chao:
        return altura_do_pulo, False
    return velocidade_y, no_chao


def movimento_p2(teclas, velocidade_movimento):
    return (int(teclas[pygame.K_d]) - int(teclas[pygame.K_a])) * velocidade_movimento
