def carregar_jogador(arquivo):
    try:
        with open(arquivo, "r", encoding="utf-8") as f:
            linhas = f.readlines()
        for linha in reversed(linhas):
            partes = linha.strip().split(",")
            if len(partes) == 3:
                try:
                    return partes[0], int(partes[1]), int(partes[2])
                except ValueError:
                    continue
    except FileNotFoundError:
        pass
    return "", 0, 0

def salvar_jogador(arquivo, nome, gols, vitorias):
    with open(arquivo, "w", encoding="utf-8") as f:
        f.write(nome + "," + str(gols) + "," + str(vitorias) + "\n")
#nao liga pra isso
