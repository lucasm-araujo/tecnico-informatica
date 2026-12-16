constexpr byte PINO_LED = 9;
constexpr byte PINO_POTENCIOMETRO = A0;
constexpr int ADC_MAXIMO = 1023;
constexpr int PWM_MAXIMO = 255;

void setup() {
  pinMode(PINO_LED, OUTPUT);
}

void loop() {
  // Converte a leitura de 10 bits do Uno para a faixa de PWM de 8 bits.
  const int leitura = analogRead(PINO_POTENCIOMETRO);
  const int brilho = map(leitura, 0, ADC_MAXIMO, 0, PWM_MAXIMO);
  analogWrite(PINO_LED, brilho);
}
