# Futebol Geométrico

Jogo de futebol 2D para dois jogadores no mesmo computador, desenvolvido como projeto final da disciplina de **Introdução à Programação** do **IFRN — Campus Pau dos Ferros**.

O projeto foi feito em Python com Pygame. Os jogadores controlam personagens geométricos, disputam a bola e tentam marcar gols antes que o cronômetro termine. O jogo também registra gols e vitórias em arquivos CSV.

## Recursos

- Partida local para dois jogadores.
- Menu para informar os nomes dos jogadores.
- Movimento, pulo, gravidade e colisões.
- Placar e cronômetro durante a partida.
- Registro de gols e vitórias por jogador em CSV.

## Controles

| Jogador | Movimento | Pulo |
| --- | --- | --- |
| Jogador 1 | Setas esquerda e direita | Seta para cima |
| Jogador 2 | A e D | W |

No menu, digite os nomes usando o teclado. Use as setas ou `Tab` para navegar, `Enter` para confirmar e clique nos botões com o mouse.

## Como executar

É necessário ter Python 3 instalado. No terminal, a partir da pasta do projeto, crie e ative um ambiente virtual e instale o Pygame:

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install pygame
```

No Windows, a ativação do ambiente virtual é feita com:

```powershell
.venv\Scripts\Activate.ps1
```

Depois, inicie o jogo com:

```bash
python main/main.py
```

## Organização do projeto

```text
main/
├── main.py          # Inicialização e fluxo principal do jogo
├── menu.py          # Menu, entrada dos nomes e seleção dos jogadores
├── movimentacao.py  # Movimento e pulo dos personagens
├── colisao.py       # Colisões entre bola, personagens, chão e gol
├── desenhar.py      # Elementos visuais da partida e do menu
├── dados.py         # Leitura e gravação das estatísticas
└── dados/
    ├── jogador1.csv # Cadastro e estatísticas dos jogadores na posição 1
    └── jogador2.csv # Cadastro e estatísticas dos jogadores na posição 2
```

Os arquivos CSV são atualizados ao fim de cada partida. Mantenha a pasta `main/dados/` junto com o código para preservar os registros.

## Sobre o trabalho

Este jogo foi criado para aplicar conceitos estudados na disciplina de Introdução à Programação, como variáveis, condicionais, repetição, funções, módulos, entrada de dados, arquivos e lógica de colisão.
