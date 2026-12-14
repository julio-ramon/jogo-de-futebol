import pygame
import colisao 
import menu
import movimentacao
import dados
import desenhar
import sons

from pathlib import Path

pasta_dados = Path(__file__).parent / "dados"

#tamanho da tela

LARGURA = 1200
ALTURA = 700

#cores 

BRANCO = (255 ,255 ,255)
AZUL_ESCURO = (0, 0 ,100)
AZUL = (100, 149, 237)
PRETO = (0 , 0 , 0)
VERDE = (0 ,100, 0)
VERMELHO = (100,0,0)

#constantes do jogo
FPS = 60
GRAVIDADE = 0.5
VELOCIDADE_MOVIMENTO = 5
TAMANHO_PERSONAGENS = (20 , 50)
ALTURA_DO_PULO = -10
ALTURA_DO_CHAO = 30
TOPO_CHAO = ALTURA - ALTURA_DO_CHAO
CHAO = ALTURA - TAMANHO_PERSONAGENS[1] - ALTURA_DO_CHAO
LARGURA_GOL = 35
ALTURA_GOL = 130
GOLS = (pygame.Rect(0, TOPO_CHAO - ALTURA_GOL, LARGURA_GOL, ALTURA_GOL),
pygame.Rect(LARGURA - LARGURA_GOL, TOPO_CHAO - ALTURA_GOL, LARGURA_GOL, ALTURA_GOL),)
TEMPO_DE_JOGO = 120 * 1000
RAIO_BOLA= 15

# variaveis de inicialização

pygame.mixer.init()
pygame.init() 
tela = pygame.display.set_mode((LARGURA , ALTURA))
pygame.display.set_caption("Futebol Geometrico")
fonte = pygame.font.SysFont("Arial",36)
relogio = pygame.time.Clock()

rodando = True

estado = "menu"


# loop do jogo

while rodando:
    relogio.tick(FPS)
    tela.fill(AZUL)

    for evento in pygame.event.get():
        #evento para fechar o jogo
        if evento.type == pygame.QUIT:
            rodando = False
    
    if estado == "menu":

        escolha, dados_jogador1, dados_jogador2 = menu.menu(tela)
        
        if escolha == "Jogar":

            #variaveis da partida

            # bola
            bola_x = LARGURA / 2
            bola_y = 300
            quiques = 2

            #personagens
            personagem1_x , personagem1_y = LARGURA - 10 - TAMANHO_PERSONAGENS[0] , CHAO
            personagem2_x , personagem2_y = 10 , CHAO
            no_chao1 = True
            no_chao2 = True

            #velocidades
            velocidade1_y = 0
            velocidade2_y = 0
            velocidade_bola_y = 1.3
            velocidade_bola_x = 0

            #gols
            gols_p1 = 0
            gols_p2 = 0
            
            tempo_no_menu = pygame.time.get_ticks()

            sons.tocar_musica()

            estado = "partida"

        elif escolha == "Sair":

            rodando = False

    elif estado == "partida":

        tempo = pygame.time.get_ticks() - tempo_no_menu

        if tempo >= TEMPO_DE_JOGO:
            sons.parar_musica()
        
            dados_jogador1[1] += gols_p1
            dados_jogador2[1] += gols_p2
            if gols_p1 > gols_p2:
                dados_jogador1[2] += 1
            elif gols_p2 > gols_p1:
                dados_jogador2[2] += 1
            dados.salvar_jogador(pasta_dados/"jogador1.csv", *dados_jogador1)
            dados.salvar_jogador(pasta_dados/"jogador2.csv", *dados_jogador2)
            # 
            estado = "mostrando resultados"
            inicio_do_resultado = pygame.time.get_ticks()

        else:

            #salva as posições antes do movimento   
            x2_anterior,y2_anterior  = personagem2_x, personagem2_y
            x1_anterior, y1_anterior = personagem1_x, personagem1_y
            bola_x_anterior, bola_y_anterior = bola_x, bola_y

            #detector de teclas
            teclas = pygame.key.get_pressed()

            # movimento personagem 1
            velocidade1_y, no_chao1 = movimentacao.pulo_p1(teclas, velocidade1_y, no_chao1, ALTURA_DO_PULO)
            movimento1_x = movimentacao.movimento_p1(teclas, VELOCIDADE_MOVIMENTO)
            personagem1_x += movimento1_x

            # movimento personagem 2
            velocidade2_y, no_chao2 = movimentacao.pulo_p2(teclas, velocidade2_y, no_chao2, ALTURA_DO_PULO)
            movimento2_x = movimentacao.movimento_p2(teclas, VELOCIDADE_MOVIMENTO)
            personagem2_x += movimento2_x

            #gravidade bola e sua movimentação 
            bola_y += velocidade_bola_y
            velocidade_bola_y += GRAVIDADE
            bola_x += velocidade_bola_x
            velocidade_bola_x *= 0.98

            # colisão da bola com o chao
            velocidade_bola_y , quiques , bola_y = colisao.bola_chao(bola_y, RAIO_BOLA, 
                                TOPO_CHAO, quiques, velocidade_bola_y)

            # colisão da bola com as traves
            (bola_x, bola_y, velocidade_bola_x, velocidade_bola_y) = colisao.traves(
                GOLS, bola_x, bola_y, bola_x_anterior, bola_y_anterior,
                velocidade_bola_x, velocidade_bola_y, RAIO_BOLA, tela)

            # verifica se o gol foi marcado
            gol_marcado = colisao.gol_marcado(bola_x, bola_y, RAIO_BOLA, GOLS)
            if gol_marcado[0]:
                if gol_marcado[1] == "gol do jogador 1":
                    gols_p1 += 1
                else:
                    gols_p2 += 1

                # reinicia as posições depois do gol
                bola_x, bola_y = LARGURA / 2, ALTURA / 2
                bola_x_anterior, bola_y_anterior = bola_x, bola_y
                velocidade_bola_x, velocidade_bola_y = 0, 1.3
                personagem1_x , personagem1_y = LARGURA - 10 - TAMANHO_PERSONAGENS[0] , CHAO
                personagem2_x , personagem2_y = 10 , CHAO
                quiques = 2  

            # Gravidade jogador 1 
            personagem1_y += velocidade1_y
            velocidade1_y += GRAVIDADE
            no_chao1 = False

            # Gravidade jogador 2 
            personagem2_y += velocidade2_y
            velocidade2_y += GRAVIDADE
            no_chao2 = False

            # Colisão com o chão
            if personagem1_y >= CHAO:
                personagem1_y = CHAO
                velocidade1_y = 0
                no_chao1 = True
        
            if personagem2_y >= CHAO:
                personagem2_y = CHAO
                velocidade2_y = 0
                no_chao2 = True
            
            # colisão do topo dos personagens
            y1, y2 = colisao.personagens_topo(
                personagem1_x, personagem1_y, personagem2_x, personagem2_y,
                y1_anterior, y2_anterior, TAMANHO_PERSONAGENS)

            if y1 != personagem1_y:
                personagem1_y = y1
                velocidade1_y = 0
                no_chao1 = True

            if y2 != personagem2_y:
                personagem2_y = y2
                velocidade2_y = 0
                no_chao2 = True

            # colisão dos personagens com as paredes
            (personagem1_x, personagem2_x, bola_x, bola_y,
            velocidade_bola_x, velocidade_bola_y) = colisao.paredes(
                personagem1_x, personagem1_y, personagem2_x, personagem2_y,
                x1_anterior, x2_anterior, TAMANHO_PERSONAGENS, RAIO_BOLA,
                bola_x, bola_y, velocidade_bola_x, velocidade_bola_y, LARGURA, ALTURA)
            
            # colisão lateral dos personagens
            personagem1_x, personagem2_x = colisao.personagens_lateral(
                personagem1_x, personagem1_y, personagem2_x, personagem2_y,
                x1_anterior, x2_anterior, TAMANHO_PERSONAGENS)
            
            # colisão dos personagens com a bola
            velocidade_bola_x, velocidade_bola_y,quiques = colisao.bola(personagem1_x,personagem1_y,
                            personagem2_x, personagem2_y, TAMANHO_PERSONAGENS,
                            RAIO_BOLA, bola_x, bola_y, bola_x_anterior, bola_y_anterior,
                            velocidade_bola_x, velocidade_bola_y, quiques,teclas)
            
            # desenhar arquibancada
            desenhar.desenhar_arquibancada(tela)

            # desenhar traves
            desenhar.desenhar_traves(GOLS,tela)
            
            # desenhar personagens
            desenhar.criar_personagens(personagem1_x, personagem1_y,personagem2_x,
                                        personagem2_y,TAMANHO_PERSONAGENS ,tela)
            # desenhar bola
            desenhar.criar_bola(bola_x, bola_y,RAIO_BOLA,tela)

            # desenhar placar
            desenhar.criar_placar(gols_p2 , gols_p1 , tela)

            # desenhar cronometro
            desenhar.criar_cronometro(TEMPO_DE_JOGO,tempo,tela)

            # desenhar chão
            desenhar.criar_chao(TOPO_CHAO, ALTURA_DO_CHAO,tela)


    elif estado == "mostrando resultados":
        if gols_p1 > gols_p2:
            resultado = f"Vitoria : {dados_jogador1[0]}"
        elif gols_p2 > gols_p1:
            resultado = f"Vitoria : {dados_jogador2[0]}"
        else:
            resultado = "Empate"

        desenhar.imprimir_resultado(resultado,tela)

        if pygame.time.get_ticks() - inicio_do_resultado >= 5 * 1000:

            estado = "menu"
        
    pygame.display.update()

pygame.quit()
