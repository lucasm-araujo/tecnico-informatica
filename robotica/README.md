# Robótica com Arduino

Atividades de eletrônica, programação e robótica do curso Técnico em Informática do IFSULDEMINAS — Campus Muzambinho, desenvolvidas entre 2022 e 2024. Os exercícios apresentam entradas e saídas digitais, leitura analógica, PWM, comunicação serial, sensores e displays.

| Categoria | Projeto | O que demonstra |
| --- | --- | --- |
| Fundamentos | [LED com botão](fundamentos/led-com-botao/) | Alternância com entrada digital e pull-up interno. |
| Fundamentos | [Semáforo de LEDs](fundamentos/semaforo/) | Saídas digitais temporizadas. |
| Fundamentos | [LED pulsante com PWM](fundamentos/led-pwm/) | Aumento e redução automáticos do brilho. |
| Sensores | [Indicador de luminosidade com LDR](sensores/sensor-luminosidade/) | Quatro LEDs indicam faixas de leitura. |
| Sensores | [Brilho com potenciômetro](sensores/potenciometro/) | Conversão de ADC para PWM. |
| Sensores | [Alarme de temperatura com NTC](sensores/alarme-temperatura/) | Temperatura em kelvin e sinal sonoro. |
| Comunicação serial | [Inspeção de bytes pela serial](comunicacao-serial/leitura-ascii/) | Valores em decimal e hexadecimal. |
| Comunicação serial | [LEDs por comando serial](comunicacao-serial/controle-leds/) | Comandos `A`, `B` e `C` alternam saídas. |
| Displays | [Mensagem em LCD 16×2](displays/display-lcd/) | Mensagem fixa em um display paralelo. |
| Atividades práticas | [Sequências de LEDs com potenciômetro](atividades-praticas/sequenciador-leds/) | Sequências e grupos de LEDs por faixa analógica. |

## Compilar e executar

1. Instale o Arduino IDE e confirme que **Arduino AVR Boards** está disponível no Gerenciador de Placas. Para o projeto de display, instale **LiquidCrystal** pelo Gerenciador de Bibliotecas.
2. Abra o arquivo `.ino` na pasta do projeto. O arquivo principal tem o mesmo nome da pasta.
3. Selecione **Arduino Uno** como referência e use **Verificar** para compilar. O Uno é compatível com os recursos usados nos sketches e aparece nas imagens originais do acervo. Isso não identifica a placa física usada em cada aula. [Documentação do Arduino Uno R3](https://docs.arduino.cc/hardware/uno-rev3/).
4. Para execução em bancada, confira a pinagem, a alimentação e as especificações dos componentes antes de selecionar a porta e usar **Carregar** manualmente. Nos exercícios com saída serial, abra o Monitor Serial a **9600 baud**.

Os sketches usam C++ e a API Arduino. A função `setup()` configura os pinos e periféricos uma vez, e `loop()` repete as leituras ou sequências. No Uno, as leituras analógicas destes exercícios vão de 0 a 1023, enquanto `analogWrite()` ajusta o ciclo de trabalho de PWM de 0 a 255 nos pinos usados para brilho.

Consulte o [registro de curadoria e validação](docs/curadoria.md) para a origem dos projetos, as variantes excluídas e a triagem dos materiais.
