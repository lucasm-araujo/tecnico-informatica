constexpr unsigned long TAXA_SERIAL = 9600;

void setup() {
  Serial.begin(TAXA_SERIAL);
}

void loop() {
  if (Serial.available() == 0) {
    return;
  }

  // A leitura é um byte. Assim, os valores de 128 a 255 também saem positivos.
  const byte valor = Serial.read();
  Serial.print(F("Caractere recebido: "));
  Serial.write(valor);
  Serial.print(F("; decimal: "));
  Serial.print(valor, DEC);
  Serial.print(F("; hexadecimal: "));
  Serial.println(valor, HEX);
}
