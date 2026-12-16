# Indicador de luminosidade com LDR

Representar a leitura de um sensor de luz em quatro LEDs.

- **Componentes** — LDR e quatro LEDs.
- **Pinagem** — Leitura analógica em A0 e LEDs em D6, D5, D4 e D3, nessa ordem.
- **Funcionamento** — A leitura define quantos LEDs ficam ligados. De 0 a 199, quatro. De 200 a 400, três. De 401 a 600, dois. De 601 a 799, um. A partir de 800, nenhum. A relação entre a leitura e a luz depende da montagem do divisor.
- **Dependências** — Arduino AVR Boards.

[Instruções gerais no Arduino IDE](../../README.md#compilar-e-executar).
