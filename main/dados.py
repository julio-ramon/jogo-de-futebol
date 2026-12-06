def carregar_jogador(arquivo):
    try:
        with open(arquivo, "r", encoding="utf-8") as f:
            linha = f.readline().strip()
        partes = linha.split(",")
        nome = partes[0]
        gols = int(partes[1])
        vitorias = int(partes[2])
        return nome, gols, vitorias
    except (FileNotFoundError, IndexError, ValueError):
        return "", 0, 0
def salvar_jogador(arquivo, nome, gols, vitorias):
    with open(arquivo, "w", encoding="utf-8") as f:
        f.write(nome + "," + str(gols) + "," + str(vitorias) + "\n")
#nao liga pra isso