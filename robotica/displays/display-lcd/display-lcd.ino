#include <LiquidCrystal.h>

constexpr byte PINO_RS = 12;
constexpr byte PINO_RW = 11;
constexpr byte PINO_ENABLE = 10;
constexpr byte PINO_D4 = 5;
constexpr byte PINO_D5 = 4;
constexpr byte PINO_D6 = 3;
constexpr byte PINO_D7 = 2;
constexpr byte PINO_AUXILIAR = 13;

// A ordem inclui o pino R/W, ligado ao Arduino no sketch original.
LiquidCrystal lcd(PINO_RS, PINO_RW, PINO_ENABLE, PINO_D4, PINO_D5, PINO_D6, PINO_D7);

void setup() {
  pinMode(PINO_AUXILIAR, OUTPUT);
  digitalWrite(PINO_AUXILIAR, HIGH);

  lcd.begin(16, 2);
  lcd.setCursor(0, 0);
  lcd.print("Arduino");
}

void loop() {
  // A mensagem é fixa e já foi escrita na inicialização.
}
