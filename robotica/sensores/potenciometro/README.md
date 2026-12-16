# Brilho com potenciômetro

Controlar o brilho de um LED com uma leitura analógica.

- **Componentes** — Potenciômetro e LED.
- **Pinagem** — Leitura do potenciômetro em A0 e LED na saída PWM D9.
- **Funcionamento** — O valor lido em A0 (0–1023 no Uno) é convertido para o brilho PWM em D9 (0–255). O pino A0 permanece fixo em todas as leituras.
- **Dependências** — Arduino AVR Boards.

[Instruções gerais no Arduino IDE](../../README.md#compilar-e-executar).
