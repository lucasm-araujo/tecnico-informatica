#include <math.h>

constexpr byte PINO_NTC = A0;
constexpr byte PINO_BUZZER = 3;
constexpr int ADC_MAXIMO = 1023;
constexpr double RESISTOR_FIXO_OHMS = 10000.0;
// Coeficientes de Steinhart–Hart do exercício.
constexpr double COEF_A = 0.001129148;
constexpr double COEF_B = 0.000234125;
constexpr double COEF_C = 0.0000000876741;
constexpr double LIMIAR_KELVIN = 235.0;
constexpr unsigned int TOM_HZ = 700;
constexpr unsigned long TAXA_SERIAL = 9600;

void setup() {
  Serial.begin(TAXA_SERIAL);
  pinMode(PINO_BUZZER, OUTPUT);
}

void loop() {
  const int leitura = analogRead(PINO_NTC);
  // Os extremos causam divisão por zero ou logaritmo de resistência zero.
  if (leitura <= 0 || leitura >= ADC_MAXIMO) {
    noTone(PINO_BUZZER);
    Serial.println(F("Leitura do NTC fora da faixa de calculo."));
    delay(1200);
    return;
  }

  const double resistencia = RESISTOR_FIXO_OHMS * (ADC_MAXIMO / double(leitura) - 1.0);
  const double logR = log(resistencia);
  const double inversoTemperatura = COEF_A + COEF_B * logR + COEF_C * pow(logR, 3);
  if (inversoTemperatura <= 0.0 || !isfinite(inversoTemperatura)) {
    noTone(PINO_BUZZER);
    Serial.println(F("Temperatura invalida para os parametros do NTC."));
    delay(1200);
    return;
  }

  const double temperatura = 1.0 / inversoTemperatura;
  Serial.print(F("Temperatura: "));
  Serial.print(temperatura);
  Serial.println(F(" K"));
  delay(1000);

  if (temperatura > LIMIAR_KELVIN) {
    tone(PINO_BUZZER, TOM_HZ);
  } else {
    noTone(PINO_BUZZER);
  }
  delay(200);
}

