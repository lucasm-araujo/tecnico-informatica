constexpr byte PINO_POTENCIOMETRO = A0;
constexpr byte PINO_AMARELO = 13;
constexpr byte PINO_VERMELHO = 12;
constexpr byte PINO_VERDE_1 = 11;
constexpr byte PINO_BRANCO = 10;
constexpr byte PINO_VERDE_2 = 9;

constexpr byte PINOS_LEDS[] = {
    PINO_AMARELO, PINO_VERMELHO, PINO_VERDE_1, PINO_BRANCO, PINO_VERDE_2};

void escreverTodos(byte estado) {
  for (byte pino : PINOS_LEDS) {
    digitalWrite(pino, estado);
  }
}

void setup() {
  pinMode(PINO_POTENCIOMETRO, INPUT);
  for (byte pino : PINOS_LEDS) {
    pinMode(pino, OUTPUT);
  }
}

void loop() {
  // Usa uma única amostra por ciclo. A entrada analógica não precisa de pull-up.
  const int leitura = analogRead(PINO_POTENCIOMETRO);
  escreverTodos(LOW);

  if (leitura <= 200) {
    delay(leitura);
    return;
  }

  if (leitura <= 400) {
    digitalWrite(PINO_AMARELO, HIGH);
    delay(100);
    digitalWrite(PINO_VERMELHO, HIGH);
    delay(300);
    digitalWrite(PINO_VERDE_1, HIGH);
    delay(500);
    digitalWrite(PINO_BRANCO, HIGH);
    delay(800);
    digitalWrite(PINO_VERDE_2, HIGH);
  } else if (leitura <= 600) {
    delay(1000);
    digitalWrite(PINO_VERDE_2, HIGH);
    delay(100);
    digitalWrite(PINO_BRANCO, HIGH);
    delay(300);
    digitalWrite(PINO_VERDE_1, HIGH);
    delay(500);
    digitalWrite(PINO_VERMELHO, HIGH);
    delay(800);
    digitalWrite(PINO_AMARELO, HIGH);
  } else if (leitura <= 800) {
    delay(1000);
    digitalWrite(PINO_VERDE_1, HIGH);
    delay(500);
    digitalWrite(PINO_VERMELHO, HIGH);
    digitalWrite(PINO_BRANCO, HIGH);
    delay(300);
    digitalWrite(PINO_VERDE_2, HIGH);
    digitalWrite(PINO_AMARELO, HIGH);
    delay(800);
  } else {
    delay(1000);
    escreverTodos(HIGH);
    delay(500);
  }

  // Conserva a pausa final proporcional à leitura do potenciômetro.
  delay(leitura);
}
