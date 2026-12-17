"""Exercício de orientação a objetos aplicado a uma locadora."""


class Filme:
    def __init__(self, codigo, nome, categoria, ano, diretor):
        self.codigo = int(codigo)
        self.nome = str(nome)
        self.categoria = str(categoria)
        self.ano = int(ano)
        self.diretor = str(diretor)
        self.locado = False
        self.ativo = True
        self.locatario = None

    def ler_dados(self):
        """Atualiza os dados básicos com valores informados no terminal."""
        self.codigo = int(input("Código: "))
        self.nome = input("Nome: ").strip()
        self.categoria = input("Categoria: ").strip()
        self.ano = int(input("Ano: "))
        self.diretor = input("Diretor: ").strip()

    def desativar(self):
        if self.locado:
            print("Um filme locado não pode ser desativado.")
        elif not self.ativo:
            print("O filme já está desativado.")
        else:
            self.ativo = False
            print("Filme desativado.")

    def ativar(self):
        if self.ativo:
            print("O filme já está ativo.")
        else:
            self.ativo = True
            print("Filme ativado.")

    def locar(self, locatario):
        if not self.ativo:
            print("O filme está desativado.")
        elif self.locado:
            print("O filme já está locado.")
        else:
            self.locado = True
            self.locatario = locatario
            print("Filme locado com sucesso.")

    def devolver(self):
        if not self.locado:
            print("O filme não está locado.")
        else:
            self.locado = False
            self.locatario = None
            print("Filme devolvido com sucesso.")

    def exibir(self):
        print(f"Código: {self.codigo}")
        print(f"Nome: {self.nome}")
        print(f"Categoria: {self.categoria}")
        print(f"Ano: {self.ano}")
        print(f"Diretor: {self.diretor}")
        print(f"Locado: {'sim' if self.locado else 'não'}")
        print(f"Ativo: {'sim' if self.ativo else 'não'}")
        print(f"Locatário: {self.locatario or 'nenhum'}")


def main():
    filme = Filme(1, "Filme Exemplo", "Drama", 2024, "Diretor Fictício")
    filme.exibir()
    filme.locar("Cliente Exemplo")
    filme.exibir()
    filme.devolver()
    filme.desativar()
    filme.exibir()


if __name__ == "__main__":
    main()
