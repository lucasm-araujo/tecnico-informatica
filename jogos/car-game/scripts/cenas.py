import pygame

from scripts.interfaces import Botao, Texto
from scripts.jogador import Jogador
from scripts.obstaculo import Obstaculo


class Partida:
    """Atualiza o carro, o obstáculo e o placar durante a corrida."""

    def __init__(self, tela):
        self.tela = tela
        self.jogador = Jogador(tela, tela.get_width() // 2, tela.get_height() - 70)
        self.obstaculo = Obstaculo(tela)
        self.estado = "partida"
        self.pontosValor = 0
        self.contador = 0
        self.pontosTexto = Texto(
            tela, str(self.pontosValor), 10, 10, (255, 255, 255), 30
        )
        self.calçada_esquerda = pygame.Rect(
            0, 0, 35, tela.get_height()
        )  # Calçada esquerda
        self.calçada_direita = pygame.Rect(315, 0, 35, tela.get_height())

    def atualizar(self):
        self.estado = "partida"
        self.jogador.atualizar()
        self.obstaculo.atualizar()

        # A pontuação avança pelo tempo de corrida.
        self.contador += 1
        if self.contador > 60:
            self.pontosValor += 1
            self.contador = 0
            self.pontosTexto.atualizarTexto(str(self.pontosValor))

        self.pontosTexto.desenhar()

        if self.obstaculo.detectarColisao(self.jogador.getRect()):
            # O controle pelas setas altera as coordenadas da lista diretamente.
            self.estado = "menu"
            self.jogador.posicao = [
                self.tela.get_width() // 2,
                self.tela.get_height() - 70,
            ]
            self.obstaculo.y = -self.obstaculo.imagem.get_height()
            self.pontosValor = 0
            self.pontosTexto.atualizarTexto(str(self.pontosValor))

        if self.jogador.getRect().colliderect(
            self.calçada_esquerda
        ) or self.jogador.getRect().colliderect(self.calçada_direita):
            self.estado = "menu"  # Muda para o menu em caso de colisão
            self.jogador.posicao = [175, 400]  # Reseta posição do jogador

        self.jogador.desenhar()
        self.obstaculo.desenhar()

        return self.estado


class Menu:
    """Aguarda o clique no botão Jogar para iniciar a corrida."""

    def __init__(self, tela):
        self.tela = tela
        self.titulo = Texto(tela, "CarGame", 100, 20, (255, 255, 255), 50)
        self.estado = "menu"
        self.botao_jogar = Botao(
            tela, "jogar", 100, 100, 50, (200, 0, 0), (255, 255, 255)
        )

    def atualizar(self):
        self.estado = "menu"
        self.titulo.desenhar()
        self.botao_jogar.desenhar()

        if self.botao_jogar.get_click():
            self.estado = "partida"

        return self.estado
