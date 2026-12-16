import pygame

from scripts.cenas import Menu, Partida


def desenhar_pista(tela, offset):
    """Usa o deslocamento da faixa central para simular movimento."""
    pygame.draw.rect(tela, (0, 0, 0), (50, 0, 250, 500))
    for y in range(0, 500, 40):
        pygame.draw.line(
            tela, (255, 255, 0), (175, y + offset), (175, y + 20 + offset), 5
        )

    pygame.draw.rect(tela, (150, 150, 150), (0, 0, 35, 500))
    pygame.draw.rect(tela, (150, 150, 150), (315, 0, 35, 500))


def main():
    """Executa as cenas e atualiza a pista a cada quadro."""
    pygame.init()
    try:
        tela = pygame.display.set_mode((350, 500))
        pygame.display.set_caption("Car Game")
        relogio = pygame.time.Clock()
        offset_pista = 0
        cenas = {"partida": Partida(tela), "menu": Menu(tela)}
        cena_atual = "menu"

        while True:
            # Encerra o loop antes que o próximo quadro acesse a janela.
            if any(evento.type == pygame.QUIT for evento in pygame.event.get()):
                break

            tela.fill((0, 0, 0))
            offset_pista = (offset_pista + 5) % 40
            desenhar_pista(tela, offset_pista)
            cena_atual = cenas[cena_atual].atualizar()
            relogio.tick(60)
            pygame.display.flip()
    finally:
        pygame.quit()


if __name__ == "__main__":
    main()
