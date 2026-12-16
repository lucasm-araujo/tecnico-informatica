"""Rotinas antigas de ranking, independentes do jogo em main.py."""

import sqlite3


def create_db():
    """Inicializa a tabela utilizada por estas rotinas."""
    conn = sqlite3.connect("game_data.db")
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS leaderboard (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            player_name TEXT NOT NULL,
            score INTEGER NOT NULL,
            total_time REAL NOT NULL
        )
    """)

    conn.commit()
    conn.close()


def add_to_leaderboard(player_name, score, total_time):
    """Registra o resultado com a duração da partida."""
    conn = sqlite3.connect("game_data.db")  # Conecta ao banco de dados
    cursor = conn.cursor()

    cursor.execute(
        """
        INSERT INTO leaderboard (player_name, score, total_time)
        VALUES (?, ?, ?)
    """,
        (player_name, score, total_time),
    )

    conn.commit()
    conn.close()


def get_leaderboard():
    """Retorna até dez resultados, em ordem decrescente de pontos."""
    conn = sqlite3.connect("game_data.db")
    cursor = conn.cursor()

    cursor.execute(
        "SELECT player_name, score, total_time FROM leaderboard ORDER BY score DESC LIMIT 10"
    )
    leaderboard = cursor.fetchall()

    conn.close()
    return leaderboard
