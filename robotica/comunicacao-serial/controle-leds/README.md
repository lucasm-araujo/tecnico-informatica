# LEDs por comando serial

Controlar três LEDs pelo Monitor Serial.

- **Componentes** — Três LEDs e computador ligado à placa por USB.
- **Pinagem** — LED de `A` em D9, de `B` em D10 e de `C` em D11. Serial a 9600 baud.
- **Funcionamento** — Cada letra maiúscula (`A`, `B` ou `C`) inverte o LED correspondente. Outros caracteres, incluindo quebras de linha, são ignorados.
- **Dependências** — Arduino AVR Boards com `Serial` nativa.

[Instruções gerais no Arduino IDE](../../README.md#compilar-e-executar).
