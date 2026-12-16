from pathlib import Path

import pygame

ASSETS = Path(__file__).resolve().parents[1] / "assets"


class Jogador:
    """Move o carro pelas setas e fornece seu retângulo de colisão."""

    def __init__(self, tela, x, y):
        self.posicao = [x, y]

        self.tamanho = (64, 100)

        self.rect = pygame.Rect(self.posicao, self.tamanho)

        self.contador = 0

        self.imagemAtual = 0

        self.tela = tela

        self.listaImagens = []

        imagem = pygame.image.load(ASSETS / "carro.png")
        imagem = pygame.transform.scale(imagem, self.tamanho)
        self.listaImagens.append(imagem)

        self.velocidade = 5

    def desenhar(self):
        self.tela.blit(self.listaImagens[self.imagemAtual], self.posicao)

    def atualizar(
        self,
    ):
        self.teclas = pygame.key.get_pressed()

        if self.teclas[pygame.K_LEFT]:
            self.posicao[0] -= self.velocidade

        if self.teclas[pygame.K_RIGHT]:
            self.posicao[0] += self.velocidade

        if self.teclas[pygame.K_UP]:
            self.posicao[1] -= self.velocidade

        if self.teclas[pygame.K_DOWN]:
            self.posicao[1] += self.velocidade

        self.rect = pygame.Rect(self.posicao, self.tamanho)

    def getRect(
        self,
    ):
        return pygame.Rect(self.posicao, self.tamanho)
