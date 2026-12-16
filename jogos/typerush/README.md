# TypeRush — Digitação Rápida

Versão final do jogo de digitação desenvolvido durante o curso Técnico em Informática do IFSULDEMINAS — Campus Muzambinho (2022–2024). O desafio é digitar palavras em inglês antes que elas caiam para fora da tela.

## Como jogar

1. Digite um apelido e pressione **Enter**. No menu, clique em **Iniciar o Jogo**.
2. Digite uma das palavras na tela. O jogo reconhece o acerto automaticamente e soma **10 pontos**. Use **Backspace** para corrigir o texto digitado.
3. Você começa com **três vidas** e perde uma por palavra que escapa. A partida termina ao perder todas as vidas ou ao alcançar **500 pontos**.
4. Pressione **1** para pausar ou continuar. Durante a partida ou nas telas de vitória e derrota, **Esc** salva a pontuação e volta ao menu. No ranking, **Esc** apenas volta ao menu.

| Fase | Pontuação inicial | Palavras disponíveis | Intervalo de aparecimento |
| --- | ---: | ---: | ---: |
| 1 | 0 | 20 | 2 s |
| 2 | 50 | 40 | 1,8 s |
| 3 | 100 | 56 | 1,5 s |

A queda fica mais rápida a cada fase. A opção **Ver o Ranking** mostra os cinco melhores resultados salvos no computador.

## Executar

O jogo usa Python, Pygame e SQLite. Use um computador com interface gráfica, Python 3.11 ou 3.12 e `pip`. Na pasta `jogos/typerush/`, execute no PowerShell:

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe main.py
```

No Linux ou macOS, use `.venv/bin/python` no lugar de `.\.venv\Scripts\python.exe`.

O jogo usa os recursos da pasta `assets/` e cria `ranking.db` junto ao `main.py` se o banco ainda não existir. O banco fica fora do versionamento. Para demonstrações, use apelidos fictícios. A execução desktop dispensa credenciais, variáveis de ambiente e servidor web. Os arquivos de integração Django presentes na pasta dependem de uma configuração de projeto ausente e não participam da execução desktop.

## Capturas de tela

As imagens foram feitas na janela do jogo com dados fictícios.

| Menu | Ranking | Vitória |
| --- | --- | --- |
| ![Menu do TypeRush](docs/screenshots/menu.png) | ![Ranking local com cinco resultados fictícios](docs/screenshots/ranking.png) | ![Tela de vitória após 500 pontos](docs/screenshots/vitoria.png) |

| Fase 1 | Fase 2 | Fase 3 |
| --- | --- | --- |
| ![Fase 1 com três vidas](docs/screenshots/fase-1.png) | ![Fase 2 após 50 pontos](docs/screenshots/fase-2.png) | ![Fase 3 após 100 pontos](docs/screenshots/fase-3.png) |

[Ver tela de fim de jogo](docs/screenshots/fim-de-jogo.png).

**Autor:** Lucas Eduardo Mendes de Araújo.
