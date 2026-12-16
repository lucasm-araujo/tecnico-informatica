import random
import tkinter as tk

# Lista de palavras para o jogo
palavras = ['python', 'desenvolvimento', 'programacao', 'jogo', 'computador', 'forca', 'algoritmo', 'tecnologia']

def escolher_palavra():
    """Escolhe uma palavra aleatória da lista"""
    return random.choice(palavras)

def exibir_palavra(palavra, letras_corretas):
    """Exibe a palavra com as letras corretas e '_' para as letras ainda não adivinhadas"""
    palavra_atual = ''
    for letra in palavra:
        if letra in letras_corretas:
            palavra_atual += letra + ' '
        else:
            palavra_atual += '_ '
    return palavra_atual.strip()

class JogoForca:
    def __init__(self, master):
        self.master = master
        self.master.title("Jogo da Forca")
        self.master.geometry("400x450")

        # Inicializa o jogo
        self.iniciar_jogo()

        # Interface
        self.label_palavra = tk.Label(master, text=self.exibir_palavra(self.palavra, self.letras_corretas), font=("Arial", 20))
        self.label_palavra.pack(pady=20)

        self.label_tentativas = tk.Label(master, text=f"Tentativas restantes: {self.tentativas}", font=("Arial", 14))
        self.label_tentativas.pack()

        self.label_erradas = tk.Label(master, text="Letras erradas: ", font=("Arial", 14))
        self.label_erradas.pack()

        self.entry_letra = tk.Entry(master, font=("Arial", 14))
        self.entry_letra.pack(pady=10)

        self.botao_adivinhar = tk.Button(master, text="Tentar Letra", font=("Arial", 14), command=self.tentar_letra)
        self.botao_adivinhar.pack(pady=10)

        self.botao_chutar_palavra = tk.Button(master, text="Chutar Palavra", font=("Arial", 14), command=self.chutar_palavra)
        self.botao_chutar_palavra.pack(pady=10)

        self.status_label = tk.Label(master, text="", font=("Arial", 14))
        self.status_label.pack(pady=10)

        self.botao_jogar_novamente = tk.Button(master, text="Jogar Novamente", font=("Arial", 14), command=self.jogar_novamente)
        self.botao_jogar_novamente.pack(pady=20)

    def iniciar_jogo(self):
        """Reinicia as variáveis para um novo jogo"""
        self.palavra = escolher_palavra()
        self.tentativas = 6
        self.letras_corretas = []
        self.letras_erradas = []

    def exibir_palavra(self, palavra, letras_corretas):
        """Atualiza a exibição da palavra"""
        palavra_atual = ''
        for letra in palavra:
            if letra in letras_corretas:
                palavra_atual += letra + ' '
            else:
                palavra_atual += '_ '
        return palavra_atual.strip()

    def tentar_letra(self):
        letra = self.entry_letra.get().lower()
        self.entry_letra.delete(0, tk.END)

        if letra in self.letras_corretas or letra in self.letras_erradas:
            self.status_label.config(text="Você já tentou essa letra. Tente outra.")
            return

        if letra in self.palavra:
            self.letras_corretas.append(letra)
            self.status_label.config(text=f"Boa! A letra '{letra}' está na palavra.")
        else:
            self.letras_erradas.append(letra)
            self.tentativas -= 1
            self.status_label.config(text=f"A letra '{letra}' não está na palavra.")

        if self.tentativas == 0:
            self.status_label.config(text=f"Você perdeu! A palavra era: {self.palavra}")
            self.botao_adivinhar.config(state=tk.DISABLED)
            self.botao_chutar_palavra.config(state=tk.DISABLED)
        elif all(letra in self.letras_corretas for letra in self.palavra):
            self.status_label.config(text=f"Parabéns! Você adivinhou a palavra: {self.palavra}")
            self.botao_adivinhar.config(state=tk.DISABLED)
            self.botao_chutar_palavra.config(state=tk.DISABLED)

        # Atualiza a interface
        self.label_palavra.config(text=self.exibir_palavra(self.palavra, self.letras_corretas))
        self.label_tentativas.config(text=f"Tentativas restantes: {self.tentativas}")
        self.label_erradas.config(text="Letras erradas: " + ', '.join(self.letras_erradas))

    def chutar_palavra(self):
        chute = self.entry_letra.get().lower()
        self.entry_letra.delete(0, tk.END)

        if chute == self.palavra:
            self.status_label.config(text=f"Parabéns! Você adivinhou a palavra: {self.palavra}")
            self.botao_adivinhar.config(state=tk.DISABLED)
            self.botao_chutar_palavra.config(state=tk.DISABLED)
        else:
            self.tentativas = 0  # O jogador perde todas as tentativas ao errar o chute
            self.status_label.config(text=f"O chute '{chute}' está incorreto. Você perdeu!")
            self.botao_adivinhar.config(state=tk.DISABLED)
            self.botao_chutar_palavra.config(state=tk.DISABLED)

        # Atualiza a interface
        self.label_tentativas.config(text=f"Tentativas restantes: {self.tentativas}")

    def jogar_novamente(self):
        """Reinicia o jogo e sorteia uma nova palavra"""
        self.iniciar_jogo()

        # Atualiza a interface com a nova palavra e reinicia os componentes
        self.label_palavra.config(text=self.exibir_palavra(self.palavra, self.letras_corretas))
        self.label_tentativas.config(text=f"Tentativas restantes: {self.tentativas}")
        self.label_erradas.config(text="Letras erradas: ")
        self.status_label.config(text="")
        self.botao_adivinhar.config(state=tk.NORMAL)
        self.botao_chutar_palavra.config(state=tk.NORMAL)

# Criação da janela principal
root = tk.Tk()
jogo = JogoForca(root)

root.mainloop()
