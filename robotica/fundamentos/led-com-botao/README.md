# LED com botão

Alternar um LED a cada pressão do botão.

- **Componentes** — Botão e LED (o LED integrado no D13 do Uno pode ser usado).
- **Pinagem** — Botão em D2, com `INPUT_PULLUP`, e saída do LED em D13.
- **Funcionamento** — D2 fica em nível alto em repouso e vai a nível baixo ao pressionar o botão. O código alterna o LED, aguarda soltar o botão e espera 100 ms.
- **Dependências** — Arduino AVR Boards.

Ligação de referência para o Uno com o LED integrado:

```text
D2 ── botão ── GND
D13 ── LED integrado da placa
```

[Instruções gerais no Arduino IDE](../../README.md#compilar-e-executar).
