import pygame
#funções de colisão
def colisao_personagens(x1,y1,x2,y2,tamanho_personagens):
    personagem1 = pygame.Rect( x1 , y1,  *tamanho_personagens)
    personagem2= pygame.Rect(x2, y2, *tamanho_personagens)
    return personagem1.colliderect(personagem2) and personagem2.colliderect(personagem1)

def colisao_personagens_topo(x1,y1,x2,y2,tamanho_personagens):
    personagem1 = pygame.Rect( x1 , y1,  *tamanho_personagens)
    personagem2= pygame.Rect(x2, y2, *tamanho_personagens)
    return personagem1.colliderect(personagem2) and personagem2.colliderect(personagem1)    


    




# def colisao_bordas(x1,y1,x2,y2,p_e, p_d):
