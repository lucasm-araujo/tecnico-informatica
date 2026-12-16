# Curadoria e validação dos sketches

Foram revisados 13 sketches. Cada um dos 10 selecionados tem uma pasta cujo nome coincide com o arquivo `.ino` principal. Os originais constam no commit de importação `2d3afd9` do repositório, sob a pasta `robotica/`.

| Origem | Projeto selecionado | Alteração principal |
| --- | --- | --- |
| `sketch_jun16b.ino` | [LED com botão](../fundamentos/led-com-botao/) | Constantes e explicação do botão ativo em nível baixo e da espera pela soltura. |
| `sketch_jun16c.ino` | [Semáforo de LEDs](../fundamentos/semaforo/) | Tempos nomeados e transição com uma cor acesa por vez. |
| `TESTEE2408.ino` | [LED pulsante com PWM](../fundamentos/led-pwm/) | Pino, passo, máximo e intervalo do PWM explicitados. |
| `ledpotenciometro_ajustedebrilhoaula1008.ino` | [Brilho com potenciômetro](../sensores/potenciometro/) | Separação entre pino A0, leitura analógica e valor PWM. |
| `LED_LDR.ino` | [Indicador de luminosidade com LDR](../sensores/sensor-luminosidade/) | Limites sem sobreposição, preservando a decisão efetiva nos limites originais. |
| `Alarme_buzzer.ino` | [Alarme de temperatura com NTC](../sensores/alarme-temperatura/) | Proteção contra divisão por zero, logaritmo de zero e resultado inválido. |
| `aula2408exercicio3.ino` | [LEDs por comando serial](../comunicacao-serial/controle-leds/) | Pinos nomeados e outros caracteres ignorados explicitamente. |
| `sketch_aug24a.ino` | [Inspeção de bytes pela serial](../comunicacao-serial/leitura-ascii/) | Bytes sem sinal e uma linha por byte no Monitor Serial. |
| `displayLCD.ino` | [Mensagem em LCD 16×2](../displays/display-lcd/) | Pinagem do construtor explicitada, mensagem de exemplo e remoção da redefinição repetida do cursor. |
| `aula_pratica.ino` | [Sequências de LEDs com potenciômetro](../atividades-praticas/sequenciador-leds/) | Faixas completas, inclusive leitura 200, e reinício visual das sequências. |

## Sketches fora do catálogo

| Original | Classificação | Motivo |
| --- | --- | --- |
| `sketch_may26a.ino` | Duplicado funcional | Mesmo código de `sketch_jun16b.ino`, com uma linha em branco a mais no início. |
| `sketch_jun23c.ino` | Versão intermediária | Repete a montagem com cinco LEDs, mas não trata leituras acima de 800 nem temporiza a ordem de acendimento. |
| `prova_pratica.ino` | Variante incompleta | Repete a montagem, relê o potenciômetro durante o teste das faixas e deixa a última faixa sem comportamento. |

## Materiais auxiliares

- Nove documentos foram triados pelo texto, estrutura e metadados. O grupo de princípios de eletrônica tem três arquivos com o mesmo texto normalizado e uma variante parcial. Há também pares PDF/ODT quase equivalentes nas atividades de introdução e em dupla.
- Os documentos têm indícios de identificação ou autoria e não têm autorização de publicação confirmada. Nenhum conteúdo didático foi copiado para os READMEs.
- As três imagens são capturas de montagens no Tinkercad. Elas mostram o Uno como referência, mas não comprovam as ligações dos sketches selecionados. Por exemplo, a imagem do potenciômetro não mostra as ligações a A0 e D9 exigidas pelo código de PWM.
- Os três sketches excluídos, os nove documentos, as três imagens e o cache `Thumbs.db` foram retirados do índice Git. As 16 cópias locais foram preservadas em `robotica/.arquivo-local/`, ignorada pelo Git, e seus hashes foram conferidos após a movimentação. O histórico de origem foi preservado.

## Validação

Os **10 sketches compilaram** para Arduino Uno (`arduino:avr:uno`) com Arduino CLI portátil 1.6.0, Arduino AVR Boards 1.8.6 e LiquidCrystal 1.0.7 no exercício do LCD. Com todos os avisos habilitados, o núcleo AVR sinalizou parâmetros não usados em seu próprio arquivo `new.cpp`.

O Uno é a referência de compilação. A placa física usada em cada aula permanece sem confirmação. A verificação foi feita sem upload e sem testes em bancada.
