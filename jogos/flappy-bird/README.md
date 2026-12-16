# Flappy Bird

Jogo desktop desenvolvido durante o curso Técnico em Informática do IFSULDEMINAS — Campus Muzambinho (2022–2024). Usa Python, Pygame e os sprites originais da pasta `assets/`.

## Objetivo e controles

Controle o pássaro e desvie dos canos enquanto o placar avança com o tempo. Ao tocar em um cano, a partida termina e o jogo volta ao menu.

- Clique em **jogar** para começar.
- Pressione **Espaço** para subir. Ao soltar a tecla, o pássaro cai por efeito da gravidade.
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

![Menu do Flappy Bird com o botão Jogar](docs/screenshots/menu.png)

![Pássaro entre os canos com um ponto no placar](docs/screenshots/partida.png)
