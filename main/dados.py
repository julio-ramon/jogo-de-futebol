def _ler_jogadores(arquivo):
    jogadores = {}
    try:
        with open(arquivo, "r", encoding="utf-8") as arq:
            for linha in arq:
                partes = linha.strip().split(",")
                if len(partes) != 3:
                    continue
                nome = partes[0].strip()
                try:
                    gols = int(partes[1])
                    vitorias = int(partes[2])
                except ValueError:
                    continue
                if nome:
                    jogadores[nome.casefold()] = (nome, gols, vitorias)
    except FileNotFoundError:
        pass 
    return jogadores


def carregar_jogador(arquivo, nome):
    nome = nome.strip()
    jogador = _ler_jogadores(arquivo).get(nome.casefold())
    if jogador is None:
        return nome, 0, 0
    return jogador


def carregar_jogadores(arquivo):
    return _ler_jogadores(arquivo)


def salvar_jogador(arquivo, nome, gols, vitorias):
    nome = nome.strip()
    jogadores = _ler_jogadores(arquivo)
    jogadores[nome.casefold()] = (nome, gols, vitorias)

    with open(arquivo, "w", encoding="utf-8") as arq:
        for nome_salvo, gols_salvos, vitorias_salvas in jogadores.values():
            arq.write(f"{nome_salvo},{gols_salvos},{vitorias_salvas}\n")
