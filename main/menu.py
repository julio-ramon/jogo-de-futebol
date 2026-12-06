import pygame
import dados
def menu(tela):
    largura, altura = tela.get_size()
    fonte_titulo = pygame.font.SysFont("arial", 56, bold=True)
    fonte_botao = pygame.font.SysFont("arial", 36)
    fonte_pequena = pygame.font.SysFont("arial", 24)
    relogio = pygame.time.Clock()
    arquivos = ["jogador1.csv", "jogador2.csv"]
    nomes = ["", ""]
    nomes_salvos = ["", ""]
    stats = [[0, 0], [0, 0]]
    for i in range(2):
        nome, gols, vitorias = dados.carregar_jogador(arquivos[i])
        nomes[i] = nome
        nomes_salvos[i] = nome
        stats[i] = [gols, vitorias]
    selecionada = 0
    caixas = [
        pygame.Rect(0, 0, 300, 50),
        pygame.Rect(0, 0, 300, 50),
        pygame.Rect(0, 0, 140, 80),
        pygame.Rect(0, 0, 200, 50),
    ]
    caixas[0].center = (largura // 4, 190)
    caixas[1].center = (largura * 3 // 4, 190)
    caixas[2].center = (largura // 2, 340)
    caixas[3].center = (largura // 2, 500)
    cores_jogador = [(220, 40, 60), (40, 70, 220)]
    while True:
        confirmou = False
        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                return "Sair", None, None
            if evento.type == pygame.MOUSEBUTTONDOWN:
                for i in range(len(caixas)):
                    if caixas[i].collidepoint(evento.pos):
                        selecionada = i
                        if i >= 2:
                            confirmou = True
            if evento.type == pygame.KEYDOWN:
                na_caixa_de_nome = selecionada < 2
                if evento.key in [pygame.K_DOWN, pygame.K_RIGHT, pygame.K_TAB]:
                    selecionada = (selecionada + 1) % 4
                elif evento.key in [pygame.K_UP, pygame.K_LEFT]:
                    selecionada = (selecionada - 1) % 4
                elif not na_caixa_de_nome and evento.key in [pygame.K_s, pygame.K_d]:
                    selecionada = (selecionada + 1) % 4
                elif not na_caixa_de_nome and evento.key in [pygame.K_w, pygame.K_a]:
                    selecionada = (selecionada - 1) % 4
                elif evento.key == pygame.K_RETURN:
                    if na_caixa_de_nome:
                        selecionada += 1
                    else:
                        confirmou = True
                elif na_caixa_de_nome:
                    if evento.key == pygame.K_BACKSPACE:
                        nomes[selecionada] = nomes[selecionada][:-1]
                    elif evento.unicode != "" and evento.unicode.isprintable() and evento.unicode != "," and len(nomes[selecionada]) < 12:
                        nomes[selecionada] += evento.unicode
        if confirmou:
            if selecionada == 2:
                jogadores = []
                for i in range(2):
                    nome = nomes[i].strip()
                    if nome == "":
                        nome = "Jogador " + str(i + 1)
                    if nome == nomes_salvos[i]:
                        gols, vitorias = stats[i]
                    else:
                        gols, vitorias = 0, 0
                    dados.salvar_jogador(arquivos[i], nome, gols, vitorias)
                    jogadores.append([nome, gols, vitorias])
                return "Jogar", jogadores[0], jogadores[1]
            if selecionada == 3:
                return "Sair", None, None
        tela.fill((34, 139, 34))
        pygame.draw.rect(tela, (255, 255, 255), (20, 20, largura - 40, altura - 40), 4)
        titulo = fonte_titulo.render("FUTEBOL GEOMÉTRICO", True, (255, 215, 0))
        tela.blit(titulo, titulo.get_rect(center=(largura // 2, 80)))
        for i in range(2):
            caixa = caixas[i]
            rotulo = fonte_pequena.render("Jogador " + str(i + 1), True, (255, 255, 255))
            tela.blit(rotulo, rotulo.get_rect(center=(caixa.centerx, 140)))
            if i == selecionada:
                pygame.draw.rect(tela, (255, 215, 0), caixa, border_radius=10)
                cor_texto = (0, 0, 0)
            else:
                pygame.draw.rect(tela, (0, 100, 0), caixa, border_radius=10)
                cor_texto = (255, 255, 255)
            texto_nome = nomes[i]
            if i == selecionada and (pygame.time.get_ticks() // 500) % 2 == 0:
                texto_nome += "|"
            if texto_nome == "":
                texto_nome = "Digite o nome"
                cor_texto = (170, 170, 170)
            texto = fonte_pequena.render(texto_nome, True, cor_texto)
            tela.blit(texto, texto.get_rect(center=caixa.center))
            corpo = pygame.Rect(0, 0, 60, 120)
            corpo.center = (caixa.centerx, 340)
            pygame.draw.rect(tela, cores_jogador[i], corpo, 5)

            if nomes[i].strip() == nomes_salvos[i]:
                gols, vitorias = stats[i]
            else:
                gols, vitorias = 0, 0
            info = fonte_pequena.render("Gols: " + str(gols) + "   Vitórias: " + str(vitorias), True, (255, 255, 255))
            tela.blit(info, info.get_rect(center=(caixa.centerx, 440)))
        caixa = caixas[2]
        if selecionada == 2:
            pygame.draw.rect(tela, (255, 215, 0), caixa, border_radius=10)
            cor_icone = (0, 0, 0)
        else:
            pygame.draw.rect(tela, (0, 100, 0), caixa, border_radius=10)
            cor_icone = (255, 255, 255)
        cx, cy = caixa.center
        pygame.draw.polygon(tela, cor_icone, [(cx - 15, cy - 25), (cx - 15, cy + 25), (cx + 25, cy)])
        caixa = caixas[3]
        if selecionada == 3:
            pygame.draw.rect(tela, (255, 215, 0), caixa, border_radius=10)
            cor_texto = (0, 0, 0)
        else:
            pygame.draw.rect(tela, (0, 100, 0), caixa, border_radius=10)
            cor_texto = (255, 255, 255)
        texto = fonte_botao.render("Sair", True, cor_texto)
        tela.blit(texto, texto.get_rect(center=caixa.center))
        ajuda = fonte_pequena.render("Setas ou TAB para mover, ENTER para confirmar", True, (255, 255, 255))
        tela.blit(ajuda, ajuda.get_rect(center=(largura // 2, 560)))
        pygame.display.flip()
        relogio.tick(60)
if __name__ == "__main__":
    pygame.init()
    tela = pygame.display.set_mode((800, 600))
    pygame.display.set_caption("Futebol Geometrico")
    escolha, jogador1, jogador2 = menu(tela)
    print(escolha, jogador1, jogador2)
    pygame.quit()
    #igrnore this