constexpr byte PINO_LDR = A0;
constexpr byte PINOS_LEDS[] = {6, 5, 4, 3};
constexpr int TOTAL_LEDS = sizeof(PINOS_LEDS) / sizeof(PINOS_LEDS[0]);

void setup() {
  for (byte pino : PINOS_LEDS) {
    pinMode(pino, OUTPUT);
  }
}

void loop() {
  const int leitura = analogRead(PINO_LDR);
  int quantidadeLigada = 0;

  // Limites ordenados para que cada leitura pertença a uma única faixa.
  if (leitura < 200) {
    quantidadeLigada = TOTAL_LEDS;
  } else if (leitura <= 400) {
    quantidadeLigada = 3;
  } else if (leitura <= 600) {
    quantidadeLigada = 2;
  } else if (leitura < 800) {
    quantidadeLigada = 1;
  }

  for (int i = 0; i < TOTAL_LEDS; ++i) {
    digitalWrite(PINOS_LEDS[i], i < quantidadeLigada ? HIGH : LOW);
  }
}
