import pygame
from pathlib import Path

caminho_audios = Path(__file__).parent / "audio"

pygame.mixer.init()
def tocar_musica():
    pygame.mixer.music.load(caminho_audios / "musica_partida.ogg")
    pygame.mixer.music.play(-1)

def parar_musica():
    pygame.mixer.music.stop()

def som_gol():
    pygame.mixer.Sound(caminho_audios/ "")