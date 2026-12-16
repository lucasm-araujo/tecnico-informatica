import random
from pathlib import Path

import pygame

ASSETS = Path(__file__).resolve().parents[1] / "assets"


class Obstaculo:
    """Desloca o cone pela pista e detecta colisões com o carro."""

    def __init__(self, tela):
        self.imagem = pygame.image.load(ASSETS / "cone.png")

        novo_tamanho = (64, 64)
        self.imagem = pygame.transform.scale(self.imagem, novo_tamanho)

        self.tela = tela

        self.x = random.randint(50, 300 - self.imagem.get_width())
        self.y = -self.imagem.get_height()

        self.velocidade = 5

    def atualizar(self):
        self.y += self.velocidade

        # O cone reaparece no topo em outra posição horizontal.
        if self.y >= self.tela.get_height():
            self.y = -self.imagem.get_height()
            self.x = random.randint(50, 300 - self.imagem.get_width())

    def desenhar(self):
        self.tela.blit(self.imagem, (self.x, self.y))

    def detectarColisao(self, rectCarro):
        rectObstaculo = pygame.Rect((self.x, self.y), self.imagem.get_size())

        return rectCarro.colliderect(rectObstaculo)
