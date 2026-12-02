import pygame
#personagem 1 :
def pulo_p1(teclas,velocidade1_y,no_chao1,ALTURA_DO_PULO) :
    if teclas[pygame.K_UP]:
            if no_chao1:
                velocidade1_y = ALTURA_DO_PULO
                no_chao1 = False
            return velocidade1_y

def movimento_p1(teclas ,  VELOCIDADE_MOVIMENTO , movimento1_x) :
      movimento1_x = int(teclas[pygame.K_RIGHT]) - int(teclas[pygame.K_LEFT]) *  VELOCIDADE_MOVIMENTO
      return movimento1_x
        
#personagem 2  :
def pulo_p2(teclas, velocidade2_y , no_chao2 , ALTURA_DO_PULO) :
     if teclas[pygame.K_w]:
             if no_chao2:
                 velocidade2_y = ALTURA_DO_PULO
                 no_chao2 = False
             return velocidade2_y

def movimento_p2(teclas ,  VELOCIDADE_MOVIMENTO , movimento2_x) :
      movimento2_x = int(teclas[pygame.K_RIGHT]) - int(teclas[pygame.K_LEFT]) *  VELOCIDADE_MOVIMENTO
      return movimento2_x