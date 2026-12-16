# Car Game

Jogo desktop desenvolvido durante o curso Técnico em Informática do IFSULDEMINAS — Campus Muzambinho (2022–2024). Usa Python, Pygame e os sprites originais da pasta `assets/`.

## Objetivo e controles

Desvie do cone e das calçadas enquanto o placar avança com o tempo. Ao colidir com um obstáculo ou uma calçada, a corrida volta ao menu.

- Clique em **jogar** para começar.
- Use as **setas** para mover o carro nas quatro direções.
- Feche a janela para sair.

## Executar

Use Python 3.11, 3.12 ou 3.13 com `venv` e `pip`. Os comandos abaixo criam um ambiente isolado no Windows. Execute-os na pasta do jogo.

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe main.py
```

No Linux ou macOS, use `.venv/bin/python` no lugar de `.\.venv\Scripts\python.exe`. Os sprites são carregados a partir da pasta do projeto. A interface usa a fonte padrão do Pygame.

## Capturas de tela

![Menu do Car Game sobre a pista](docs/screenshots/menu.png)

![Carro e cone na pista com um ponto no placar](docs/screenshots/partida.png)
