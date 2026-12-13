import pygame
from pathlib import Path
 # cores
BRANCO = (255 ,255 ,255)
AZUL_ESCURO = (0, 0 ,100)
AZUL = (100, 149, 237)
PRETO = (0 , 0 , 0)
VERDE = (0 ,100, 0)
VERMELHO = (100,0,0)

ALTURA_DO_CHAO = 30

LARGURA = 1200
ALTURA = 700
#fonte
pygame.init()
fonte = pygame.font.SysFont("Arial",36)


# funcões
def criar_personagens(personagem1_x, personagem1_y,personagem2_x, personagem2_y,TAMANHO_PERSONAGENS ,tela) :
    pygame.draw.rect(tela,AZUL_ESCURO, (personagem1_x, personagem1_y, *TAMANHO_PERSONAGENS))
    pygame.draw.rect(tela,VERMELHO, (personagem2_x, personagem2_y, *TAMANHO_PERSONAGENS))

def criar_bola(bola_x, bola_y,raio_bola,tela) :
    pygame.draw.circle(tela, BRANCO , (bola_x, bola_y) , raio_bola)
    pygame.draw.circle(tela, PRETO , (bola_x, bola_y) , raio_bola , 2)

def criar_placar(gols_p2,gols_p1,tela) :
    placar = fonte.render(f"{gols_p2}  -  {gols_p1}", True, PRETO)
    posicao_placar = ((LARGURA - placar.get_width()) / 2, 40)
    tela.blit(placar, posicao_placar)
    

def criar_chao(TOPO_CHAO, ALTURA_DO_CHAO,tela) :
    pygame.draw.rect(tela, VERDE, (0, TOPO_CHAO, LARGURA, ALTURA_DO_CHAO))

def criar_cronometro(TEMPO_DE_JOGO,tempo,tela) :
    tempo_restante = max(0, TEMPO_DE_JOGO - tempo)
    segundos = tempo_restante // 1000
    minutos = segundos // 60
    segundos = segundos % 60
    texto_tempo = fonte.render(f"{minutos:02}:{segundos:02}" , True,PRETO)
    tela.blit(texto_tempo , texto_tempo.get_rect(center=(LARGURA//2 , 90)))

def imprimir_resultado(resultado,tela) :
    texto_resultado = fonte.render(resultado,  True, PRETO)
    tela.blit(texto_resultado, ((LARGURA - texto_resultado.get_width()) / 2, (ALTURA - texto_resultado.get_height()) / 2))

def desenhar_arquibancada(tela):
    caminho = Path(__file__).parent / "assets" / "arquibancada.png"
    imagem_arquibancada = pygame.image.load(caminho).convert_alpha()
    tela.blit(imagem_arquibancada, (0,ALTURA - imagem_arquibancada.get_height()))

def desenhar_traves(gols,tela):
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
    