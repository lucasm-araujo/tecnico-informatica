constexpr byte PINO_LED = 13;
constexpr byte PINO_BOTAO = 2;
constexpr unsigned long TEMPO_ANTIRREBOTE_MS = 100;
bool ledLigado = false;

void setup() {
  pinMode(PINO_LED, OUTPUT);
  pinMode(PINO_BOTAO, INPUT_PULLUP);
}

void loop() {
  // Com o pull-up interno, o botão pressionado leva a entrada a LOW.
  if (digitalRead(PINO_BOTAO) == LOW) {
    ledLigado = !ledLigado;
    digitalWrite(PINO_LED, ledLigado ? HIGH : LOW);

    // Aguarda soltar o botão para alternar uma única vez por pressão.
    while (digitalRead(PINO_BOTAO) == LOW) {
    }
    delay(TEMPO_ANTIRREBOTE_MS);
  }
}
