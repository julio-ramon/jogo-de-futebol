import pygame
pygame.init()
largura_menu=0
#cores 
azul=(0, 0, 139)
vermelho=(139, 0, 0)
preto=(0,0,0)
def menu(tela, largura, altura, largura_menu , altura_menu):
    pygame.draw.rect(tela,azul,((largura/2)-(largura_menu/2), altura/2-altura_menu/2, largura_menu , altura_menu))