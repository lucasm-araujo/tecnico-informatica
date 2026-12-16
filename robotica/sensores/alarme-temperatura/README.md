# Alarme de temperatura com NTC

Estimar a temperatura de um termistor e acionar um buzzer.

- **Componentes** — Termistor NTC, resistor fixo de 10 kΩ assumido pela fórmula e buzzer.
- **Pinagem** — Leitura do divisor em A0 e buzzer em D3. Monitor Serial a 9600 baud.
- **Funcionamento** — Calcula a temperatura em kelvin pela equação de Steinhart–Hart. Acima de 235 K, emite um tom de 700 Hz. Nos extremos do ADC (0 e 1023), interrompe o tom e sinaliza a leitura inválida. O limiar de 235 K é o valor do exercício, sem calibração validada.
- **Dependências** — Arduino AVR Boards e `math.h`, fornecida pela ferramenta AVR.

[Instruções gerais no Arduino IDE](../../README.md#compilar-e-executar).
