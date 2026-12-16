# Jogo da Forca

Jogo de adivinhação desenvolvido durante o curso Técnico em Informática do IFSULDEMINAS — Campus Muzambinho (2022–2024). A interface desktop usa Python e Tkinter.

## Objetivo e controles

Descubra a palavra sorteada de uma lista interna antes de esgotar as seis tentativas. Digite no campo de texto e use os botões da janela.

- **Tentar Letra** revela as posições de uma letra correta. Uma letra errada consome uma tentativa. Entradas inválidas e letras repetidas recebem um aviso sem consumir tentativas.
- **Chutar Palavra** compara o chute com a palavra inteira. Um chute errado encerra a rodada.
- **Jogar Novamente** sorteia uma palavra e restaura as seis tentativas.
- Feche a janela para sair.

## Executar

Use uma instalação do Python com suporte a Tcl/Tk. O Tkinter faz parte da biblioteca padrão e dispensa dependências via pip. Para conferir o ambiente e iniciar o jogo no Windows, execute na pasta do projeto:

```powershell
py -3.13 -m tkinter
py -3.13 "jogoda forca.py"
```

O primeiro comando deve abrir a janela de demonstração do Tkinter. Se houver erro de Tcl/Tk, use uma instalação do Python que inclua esse componente. Também é possível executar com `python "jogoda forca.py"` quando `python` já aponta para o interpretador correto.

## Capturas de tela

![Tela inicial com seis tentativas](docs/screenshots/inicio.png)

![Rodada com uma letra revelada e cinco tentativas restantes](docs/screenshots/partida.png)
