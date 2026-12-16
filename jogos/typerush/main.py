"""TypeRush, jogo desktop de digitação com ranking local."""

import random
import sqlite3
from contextlib import closing
from pathlib import Path

import pygame

WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
RED = (200, 0, 0)
BLUE = (0, 0, 200)
WIDTH, HEIGHT = 500, 800
FPS = 60

PROJECT_DIR = Path(__file__).resolve().parent
ASSETS = PROJECT_DIR / "assets"
DB_PATH = PROJECT_DIR / "ranking.db"

# As fases seguintes incluem as palavras das anteriores.
words_phase_1 = [
    "apple",
    "banana",
    "cat",
    "dog",
    "elephant",
    "fish",
    "guitar",
    "house",
    "ice",
    "jungle",
    "book",
    "cloud",
    "river",
    "snake",
    "train",
    "pencil",
    "flower",
    "plane",
    "chair",
    "bread",
]

words_phase_2 = words_phase_1 + [
    "kiwi",
    "lemon",
    "mouse",
    "night",
    "ocean",
    "parrot",
    "queen",
    "rose",
    "sun",
    "tree",
    "table",
    "castle",
    "garden",
    "forest",
    "bridge",
    "candle",
    "mirror",
    "basket",
    "shadow",
    "mountain",
]

words_phase_3 = words_phase_2 + [
    "universe",
    "vaccine",
    "water",
    "xylophone",
    "yellow",
    "zebra",
    "galaxy",
    "engine",
    "compass",
    "rainbow",
    "diamond",
    "volcano",
    "satellite",
    "emerald",
    "hurricane",
    "pyramid",
]


def setup_display():
    """Abre a janela e carrega os recursos usados pelas telas."""
    global screen, font, wallpapers, heart_image

    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption("Jogo de Digitação Rápida")
    font = pygame.font.Font(None, 36)
    wallpapers = {
        phase: pygame.transform.scale(
            pygame.image.load(ASSETS / f"fase{phase}.png"), (WIDTH, HEIGHT)
        )
        for phase in (1, 2, 3)
    }
    heart_image = pygame.transform.scale(
        pygame.image.load(ASSETS / "heart.png"), (40, 40)
    )


def setup_ranking(conn):
    """Cria a tabela apenas quando ela ainda não existe."""
    with conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS ranking (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nome TEXT NOT NULL,
                pontuacao INTEGER NOT NULL
            )
            """)


def save_score(conn, name, score):
    """Persiste o resultado da partida no ranking local."""
    with conn:
        conn.execute(
            "INSERT INTO ranking (nome, pontuacao) VALUES (?, ?)", (name, score)
        )


def draw_start_screen():
    screen.fill(WHITE)
    title_text = font.render("Jogo de Digitação Rápida", True, BLUE)
    screen.blit(title_text, (WIDTH // 2 - title_text.get_width() // 2, HEIGHT // 4))

    start_text = font.render("Clique para Iniciar o Jogo", True, BLACK)
    screen.blit(
        start_text, (WIDTH // 2 - start_text.get_width() // 2, HEIGHT // 2 - 50)
    )

    ranking_text = font.render("Clique para Ver o Ranking", True, BLACK)
    screen.blit(
        ranking_text, (WIDTH // 2 - ranking_text.get_width() // 2, HEIGHT // 2 + 50)
    )

    pygame.display.flip()


def draw_ranking(conn):
    """Exibe as cinco melhores pontuações salvas no banco local."""
    screen.fill(WHITE)
    ranking_title = font.render("Ranking", True, BLUE)
    screen.blit(ranking_title, (WIDTH // 2 - ranking_title.get_width() // 2, 50))

    players = conn.execute(
        "SELECT nome, pontuacao FROM ranking ORDER BY pontuacao DESC LIMIT 5"
    ).fetchall()

    y_offset = 150
    for idx, (name, score) in enumerate(players):
        ranking_text = font.render(f"{idx + 1}. {name} - {score} pontos", True, BLACK)
        screen.blit(ranking_text, (50, y_offset))
        y_offset += 40

    back_text = font.render("Pressione ESC para voltar", True, RED)
    screen.blit(back_text, (WIDTH // 2 - back_text.get_width() // 2, HEIGHT - 100))

    pygame.display.flip()


def draw_hearts(hearts_left):
    for i in range(hearts_left):
        screen.blit(heart_image, (10 + i * 50, 50))


def draw_screen(words, score, phase, user_input):
    """Desenha a fase e o texto em edição, com contraste para cada fundo."""
    screen.blit(wallpapers[phase], (0, 0))

    falling_word_color = BLACK if phase == 1 else WHITE
    user_input_color = WHITE if phase in (1, 3) else RED

    phase_text = font.render(f"Fase: {phase}", True, WHITE)
    screen.blit(phase_text, (10, 10))

    score_text = font.render(f"Pontuação: {score}", True, WHITE)
    screen.blit(score_text, (WIDTH - 200, 10))

    for word in words:
        word_surface = font.render(word["text"], True, falling_word_color)
        screen.blit(word_surface, (word["x"], word["y"]))

    input_surface = font.render(f"Digite: {user_input}", True, user_input_color)
    screen.blit(input_surface, (WIDTH // 2 - 100, HEIGHT - 50))


def draw_result(message, color):
    screen.fill(WHITE)
    over_text = font.render(message, True, color)
    screen.blit(over_text, (WIDTH // 2 - over_text.get_width() // 2, HEIGHT // 3))

    instruction_text = font.render("Pressione ESC para voltar ao menu", True, BLACK)
    screen.blit(
        instruction_text, (WIDTH // 2 - instruction_text.get_width() // 2, HEIGHT // 2)
    )

    pygame.display.flip()


def draw_username_screen(username):
    screen.fill(WHITE)
    prompt_text = font.render("Digite seu nome de usuário:", True, BLUE)
    screen.blit(prompt_text, (WIDTH // 2 - prompt_text.get_width() // 2, HEIGHT // 4))

    username_text = font.render(username, True, BLACK)
    screen.blit(
        username_text, (WIDTH // 2 - username_text.get_width() // 2, HEIGHT // 2)
    )

    pygame.display.flip()


def wait_for_result(conn, username, score, clock, message, color):
    """Salva ao voltar ao menu com Esc e permite fechar a janela."""
    draw_result(message, color)
    while True:
        clock.tick(FPS)
        events = pygame.event.get()
        if any(event.type == pygame.QUIT for event in events):
            return False
        if any(
            event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE
            for event in events
        ):
            save_score(conn, username, score)
            return True


def game_loop(conn, username, clock):
    """Executa a partida e indica se deve retornar ao menu."""
    score = 0
    phase = 1
    words = []
    user_input = ""
    word_speed = 0.2
    word_interval = 2000
    last_word_time = pygame.time.get_ticks()
    hearts_left = 3
    paused_at = None

    while True:
        # O limite estabiliza a queda das palavras, medida por quadro.
        clock.tick(FPS)
        now = pygame.time.get_ticks()
        events = pygame.event.get()
        if any(event.type == pygame.QUIT for event in events):
            return False

        for event in events:
            if event.type != pygame.KEYDOWN:
                continue
            if event.key == pygame.K_1:
                if paused_at is None:
                    paused_at = now
                else:
                    # O tempo em pausa não adianta o próximo aparecimento.
                    last_word_time += now - paused_at
                    paused_at = None
            elif paused_at is None:
                if event.key == pygame.K_BACKSPACE:
                    user_input = user_input[:-1]
                elif event.key == pygame.K_ESCAPE:
                    save_score(conn, username, score)
                    return True
                elif event.unicode.isprintable():
                    user_input += event.unicode

        if paused_at is not None:
            pause_text = font.render(
                "Jogo Pausado - Pressione '1' para continuar", True, RED
            )
            screen.fill(WHITE)
            screen.blit(
                pause_text, (WIDTH // 2 - pause_text.get_width() // 2, HEIGHT // 2)
            )
            pygame.display.flip()
            continue

        if now - last_word_time > word_interval:
            word_list = (words_phase_1, words_phase_2, words_phase_3)[phase - 1]
            words.append(
                {
                    "text": random.choice(word_list),
                    "x": random.randint(50, WIDTH - 150),
                    "y": -50,
                }
            )
            last_word_time = now

        # O acerto é automático, sem precisar pressionar Enter.
        for word in words:
            if user_input.lower() == word["text"].lower():
                words.remove(word)
                score += 10
                user_input = ""
                break

        # Percorre uma cópia para contabilizar todas as palavras que escaparem.
        for word in words[:]:
            word["y"] += word_speed
            if word["y"] > HEIGHT:
                words.remove(word)
                hearts_left -= 1
                if hearts_left == 0:
                    return wait_for_result(
                        conn, username, score, clock, "GAME OVER", RED
                    )

        if score >= 50 and phase == 1:
            phase = 2
            word_speed = 0.4
            word_interval = 1800
        elif score >= 100 and phase == 2:
            phase = 3
            word_speed = 0.7
            word_interval = 1500
        elif score >= 500 and phase == 3:
            return wait_for_result(
                conn, username, score, clock, "Parabéns! Você venceu!", BLUE
            )

        draw_screen(words, score, phase, user_input)
        draw_hearts(hearts_left)
        pygame.display.flip()


def run_menu(conn):
    """Alterna entre a entrada de nome, o menu, a partida e o ranking."""
    clock = pygame.time.Clock()
    username = ""
    state = "username"
    draw_username_screen(username)

    while True:
        clock.tick(FPS)
        events = pygame.event.get()
        if any(event.type == pygame.QUIT for event in events):
            return

        for event in events:
            if state == "username" and event.type == pygame.KEYDOWN:
                if event.key == pygame.K_RETURN:
                    if username:
                        state = "start"
                        draw_start_screen()
                else:
                    if event.key == pygame.K_BACKSPACE:
                        username = username[:-1]
                    elif event.unicode.isprintable():
                        username += event.unicode
                    draw_username_screen(username)

            elif state == "start" and event.type == pygame.MOUSEBUTTONDOWN:
                _, mouse_y = event.pos
                if HEIGHT // 2 - 50 <= mouse_y < HEIGHT // 2 + 50:
                    state = "game"
                    break
                if HEIGHT // 2 + 50 <= mouse_y <= HEIGHT // 2 + 150:
                    state = "ranking"
                    draw_ranking(conn)

            elif state == "ranking" and event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    state = "start"
                    draw_start_screen()

        if state == "game":
            if not game_loop(conn, username, clock):
                return
            state = "start"
            draw_start_screen()


def main():
    """Libera a janela e a conexão SQLite ao sair de qualquer tela."""
    pygame.init()
    try:
        setup_display()
        with closing(sqlite3.connect(DB_PATH)) as conn:
            setup_ranking(conn)
            run_menu(conn)
    finally:
        pygame.quit()


if __name__ == "__main__":
    main()
