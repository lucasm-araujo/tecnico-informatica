# Game Design Document (GDD) – Jogo da Forca

**Título do Jogo:** Jogo da Forca  
**Plataforma:** Desktop  
**Tecnologia:** Python (pygame)

---

## 🎮 Visão Geral
O **Jogo da Forca** é uma recriação do clássico desafio de adivinhação. O jogador deve descobrir uma palavra secreta, tentando letras uma por vez. A cada erro, uma parte da forca é desenhada. O objetivo é adivinhar a palavra antes que as tentativas acabem.

---

## 🎯 Objetivo
Adivinhar a palavra secreta antes de esgotar o número de tentativas disponível.  
O jogador pode tentar uma letra por vez ou chutar a palavra inteira.

---

## 🕹️ Gameplay

1. **Escolha da Palavra:**  
   O jogo escolhe automaticamente uma palavra aleatória dentro de uma lista predefinida.

2. **Tentativas:**  
   O jogador inicia com **6 tentativas**. Cada erro reduz esse número.

3. **Adivinhação de Letras:**  
   - Se a letra estiver na palavra, ela aparece nas posições corretas.  
   - Caso contrário, uma tentativa é perdida.

4. **Chute de Palavra:**  
   O jogador pode tentar adivinhar a palavra inteira a qualquer momento.

5. **Finalização:**  
   - Vitória: ao adivinhar todas as letras ou acertar a palavra completa.  
   - Derrota: ao acabar o número de tentativas.

---

## 🖥️ Interface do Jogo
A interface gráfica utiliza **Tkinter**, contendo:

- **Label da palavra:** mostra o progresso (letras descobertas e ocultas).
- **Label de tentativas:** indica quantas tentativas restam.
- **Label de letras erradas:** lista todas as letras incorretas já tentadas.
- **Campo de entrada:** para o jogador inserir uma letra ou uma palavra inteira.
- **Botões:**
  - **Tentar Letra** – verifica uma letra.
  - **Chutar Palavra** – tenta adivinhar a palavra inteira.
  - **Jogar Novamente** – reinicia o jogo com uma nova palavra.

---

## 📏 Regras do Jogo

### 1. Tentativas e Erros
- O jogador começa com **6 tentativas**.
- Cada erro reduz uma tentativa.
- Vitória ao adivinhar a palavra ou todas as letras.
- Derrota quando as tentativas chegam a zero.

### 2. Entrada do Jogador
- O jogador pode tentar:  
  - **Uma letra**  
  - **A palavra inteira**
- Letras repetidas são ignoradas com aviso.
- Letras já adivinhadas não podem ser tentadas novamente.

---

## ⚙️ Elementos e Mecânicas

- **Palavra Secreta:** Escolhida aleatoriamente de uma lista pré-definida.
- **Tentativas Restantes:** Começa em 6, reduz a cada erro.
- **Erros:** Letras incorretas vão para a lista de erros exibida na interface.
- **Vitória:** Todas as letras descobertas ou chute correto.
- **Derrota:** Tentativas chegam a zero sem descobrir a palavra.

---

## ⭐ Funcionalidades Especiais

1. **Reinício de Jogo:**  
   Botão “Jogar Novamente” reinicia tudo com uma nova palavra.

2. **Feedback Imediato:**  
   A interface mostra imediatamente se a letra/palavra está correta ou errada.

3. **Controle de Estado:**  
   O jogo monitora tentativas restantes, letras certas, letras erradas e atualiza a interface a cada jogada.

---
