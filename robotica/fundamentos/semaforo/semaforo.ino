constexpr byte PINO_VERMELHO = 10;
constexpr byte PINO_AMARELO = 9;
constexpr byte PINO_VERDE = 8;
constexpr unsigned long TEMPO_AMARELO_MS = 2000;
constexpr unsigned long TEMPO_VERMELHO_MS = 5000;
constexpr unsigned long TEMPO_VERDE_MS = 5000;

void setup() {
  pinMode(PINO_VERMELHO, OUTPUT);
  pinMode(PINO_AMARELO, OUTPUT);
  pinMode(PINO_VERDE, OUTPUT);
}

void loop() {
  // Repetição do ciclo amarelo, vermelho e verde, com um LED por vez.
  digitalWrite(PINO_VERMELHO, LOW);
  digitalWrite(PINO_VERDE, LOW);
  digitalWrite(PINO_AMARELO, HIGH);
  delay(TEMPO_AMARELO_MS);

  digitalWrite(PINO_AMARELO, LOW);
  digitalWrite(PINO_VERMELHO, HIGH);
  delay(TEMPO_VERMELHO_MS);

  digitalWrite(PINO_VERMELHO, LOW);
  digitalWrite(PINO_VERDE, HIGH);
  delay(TEMPO_VERDE_MS);
}
