import pygame

from scripts.cenas import Menu, Partida


def main():
    """Executa o menu e a partida usando a mesma janela."""
    pygame.init()
    try:
        tela = pygame.display.set_mode((600, 400))
        pygame.display.set_caption("FlappyBird Clone")
        relogio = pygame.time.Clock()
        cor_fundo = (86, 148, 214)
        cenas = {"partida": Partida(tela), "menu": Menu(tela)}
        cena_atual = "menu"

        while True:
            # Encerra o loop antes que o próximo quadro acesse a janela.
            if any(evento.type == pygame.QUIT for evento in pygame.event.get()):
                break

            tela.fill(cor_fundo)
            cena_atual = cenas[cena_atual].atualizar()
            relogio.tick(60)
            pygame.display.flip()
    finally:
        pygame.quit()


if __name__ == "__main__":
    main()
