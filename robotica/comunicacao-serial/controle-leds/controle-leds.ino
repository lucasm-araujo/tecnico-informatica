constexpr byte PINO_LED_A = 9;
constexpr byte PINO_LED_B = 10;
constexpr byte PINO_LED_C = 11;
constexpr unsigned long TAXA_SERIAL = 9600;

void setup() {
  Serial.begin(TAXA_SERIAL);
  pinMode(PINO_LED_A, OUTPUT);
  pinMode(PINO_LED_B, OUTPUT);
  pinMode(PINO_LED_C, OUTPUT);
}

void loop() {
  if (Serial.available() == 0) {
    return;
  }

  // Cada letra maiúscula alterna seu LED, sem afetar os demais.
  switch (Serial.read()) {
    case 'A':
      digitalWrite(PINO_LED_A, !digitalRead(PINO_LED_A));
      break;
    case 'B':
      digitalWrite(PINO_LED_B, !digitalRead(PINO_LED_B));
      break;
    case 'C':
      digitalWrite(PINO_LED_C, !digitalRead(PINO_LED_C));
      break;
    default:
      break;
  }
}
