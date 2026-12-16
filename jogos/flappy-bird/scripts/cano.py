import random
from pathlib import Path

import pygame

ASSETS = Path(__file__).resolve().parents[1] / "assets"


class Cano:
    """Move um par de canos e verifica colisões com o pássaro."""

    def __init__(self, tela):
        self.imagem = pygame.image.load(ASSETS / "cano.png")
        self.tela = tela
        self.altura_base = random.randint(100, 300)
        self.x = tela.get_width()
        self.distancia = 50
        # A altura base marca o centro da abertura entre os canos.
        self.cano_cima = self.altura_base - self.imagem.get_height() - self.distancia
        self.cano_baixo = self.altura_base + self.distancia
        self.velocidade = 2

    def atualizar(self):
        self.x -= self.velocidade
        if self.x <= -self.imagem.get_width():
            # Reaparece à direita com uma nova abertura após sair da tela.
            self.x = self.tela.get_width()
            self.altura_base = random.randint(100, 300)
            self.cano_cima = (
                self.altura_base - self.imagem.get_height() - self.distancia
            )
            self.cano_baixo = self.altura_base + self.distancia

    def desenhar(self):
        imagem_invertida = pygame.transform.flip(self.imagem, False, True)
        self.tela.blit(imagem_invertida, (self.x, self.cano_cima))
        self.tela.blit(self.imagem, (self.x, self.cano_baixo))

    def detectarColisao(self, rectJogador):
        rectCanoCima = pygame.Rect((self.x, self.cano_cima), self.imagem.get_size())
        rectCanoBaixo = pygame.Rect((self.x, self.cano_baixo), self.imagem.get_size())

        if rectJogador.colliderect(rectCanoCima) or rectJogador.colliderect(
            rectCanoBaixo
        ):
            return True
        else:
            return False
