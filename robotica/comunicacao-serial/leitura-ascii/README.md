# Inspeção de bytes pela serial

Relacionar caracteres enviados com seus valores em decimal e hexadecimal.

- **Componentes** — Computador ligado à placa por USB. Sem componentes externos no código.
- **Pinagem** — Usa a serial da placa a 9600 baud, sem configurar pinos externos no sketch.
- **Funcionamento** — Mostra o caractere recebido e os valores numéricos do byte. Escolha **Sem fim de linha** no Monitor Serial para enviar somente o que digitou. Caracteres UTF-8 fora do ASCII podem chegar em mais de um byte.
- **Dependências** — Arduino AVR Boards com `Serial` nativa.

[Instruções gerais no Arduino IDE](../../README.md#compilar-e-executar).
