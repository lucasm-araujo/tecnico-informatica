constexpr byte PINO_LED = 9;
constexpr int PWM_MAXIMO = 255;
constexpr int PASSO_PWM = 5;
constexpr unsigned long INTERVALO_MS = 30;

void setup() {
  pinMode(PINO_LED, OUTPUT);
}

void loop() {
  // Aumenta e reduz o ciclo de trabalho do PWM em passos de 5.
  for (int brilho = 0; brilho <= PWM_MAXIMO; brilho += PASSO_PWM) {
    analogWrite(PINO_LED, brilho);
    delay(INTERVALO_MS);
  }

  for (int brilho = PWM_MAXIMO; brilho >= 0; brilho -= PASSO_PWM) {
    analogWrite(PINO_LED, brilho);
    delay(INTERVALO_MS);
  }
}
