# Mensagem em LCD 16×2

Mostrar uma mensagem fixa em um display alfanumérico.

- **Componentes** — Display LCD 16×2 paralelo.
- **Pinagem** — RS → D12, R/W → D11, E → D10, DB4 → D5, DB5 → D4, DB6 → D3 e DB7 → D2. O D13 é uma saída auxiliar mantida em nível alto, cuja ligação elétrica não foi confirmada.
- **Funcionamento** — O `setup()` configura o display e escreve **Arduino** na primeira linha. A mensagem permanece no display sem reescrita no `loop()`. Alimentação e contraste dependem do módulo.
- **Dependências** — `LiquidCrystal` (versão local 1.0.7) e Arduino AVR Boards.

[Instruções gerais no Arduino IDE](../../README.md#compilar-e-executar).
