# Sequências de LEDs com potenciômetro

Selecionar padrões luminosos por faixa de leitura analógica.

- **Componentes** — Potenciômetro e cinco LEDs.
- **Pinagem** — Potenciômetro em A0. LEDs amarelo em D13, vermelho em D12, verde 1 em D11, branco em D10 e verde 2 em D9.
- **Funcionamento** — Até 200 mantém os LEDs apagados. De 201 a 400 acende em ordem direta, de 401 a 600 em ordem inversa, de 601 a 800 em grupos e acima de 800 acende todos juntos. Ao fim do ciclo há uma pausa em milissegundos proporcional à leitura.
- **Dependências** — Arduino AVR Boards.

[Instruções gerais no Arduino IDE](../../README.md#compilar-e-executar).
