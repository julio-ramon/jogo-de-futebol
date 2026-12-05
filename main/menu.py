import pygame

def menu(tela):
    largura, altura = tela.get_size()
    fonte_titulo = pygame.font.SysFont("arial", 64, bold=True)
    fonte_botao = pygame.font.SysFont("arial", 36)
    relogio = pygame.time.Clock()
    opcoes = ["Jogar","Opções","Sair"]
    selecionada = 0
    while True:
        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                return "Sair"
            if evento.type == pygame.KEYDOWN:
                if evento.key == pygame.K_DOWN or evento.key == pygame.K_s:
                    selecionada = (selecionada + 1) % len(opcoes)
                if evento.key == pygame.K_UP or evento.key == pygame.K_w:
                    selecionada = (selecionada - 1) % len(opcoes)
                if evento.key == pygame.K_RETURN:
                    return opcoes[selecionada]
        tela.fill((34, 139, 34))
        pygame.draw.rect(tela, (255, 255, 255), (20, 20, largura - 40, altura - 40), 4)
        titulo = fonte_titulo.render("futebol geometrico", True, (255, 215, 0))
        tela.blit(titulo, titulo.get_rect(center=(largura // 2, 120)))
        for i in range(len(opcoes)):
            caixa = pygame.Rect(0, 0, 300, 55)
            caixa.center = (largura // 2, 280 + i * 80)
            if i == selecionada:
                pygame.draw.rect(tela, (255, 215, 0), caixa, border_radius=10)
                cor_texto = (0, 0, 0)
            else:
                pygame.draw.rect(tela, (0, 100, 0), caixa, border_radius=10)
                cor_texto = (255, 255, 255)
            texto = fonte_botao.render(opcoes[i], True, cor_texto)
            tela.blit(texto, texto.get_rect(center=caixa.center))
        pygame.display.flip()
        relogio.tick(60)