"""Versão inicial da locadora LIOS, baseada em listas e dicionários."""

FILMES = [
    {"id": 1, "titulo": "Horizonte Azul", "diretor": "Ana Exemplo", "ano": 2021, "genero": "Drama"},
    {"id": 2, "titulo": "Rota Estelar", "diretor": "Bruno Modelo", "ano": 2022, "genero": "Aventura"},
    {"id": 3, "titulo": "Código Secreto", "diretor": "Carla Teste", "ano": 2023, "genero": "Suspense"},
]
CLIENTES = [
    {"id": 1, "nome": "Cliente Exemplo", "telefone": "(00) 90000-0001"},
    {"id": 2, "nome": "Pessoa Fictícia", "telefone": "(00) 90000-0002"},
]


def ler_inteiro(mensagem):
    try:
        return int(input(mensagem))
    except ValueError:
        return -1


def listar_filmes():
    print("\n=== Filmes disponíveis ===")
    for filme in FILMES:
        print(f"{filme['id']} - {filme['titulo']} ({filme['ano']}) - {filme['genero']}")


def area_clientes():
    codigo = ler_inteiro("Código do cliente: ")
    cliente = next((item for item in CLIENTES if item["id"] == codigo), None)
    if cliente is None:
        print("Cliente não encontrado.")
        return
    while True:
        print("\n1 - Listar clientes\n2 - Meus dados\n3 - Voltar")
        opcao = ler_inteiro("Opção: ")
        if opcao == 1:
            for item in CLIENTES:
                print(f"{item['id']} - {item['nome']}")
        elif opcao == 2:
            print(f"Nome: {cliente['nome']}")
            print(f"Telefone: {cliente['telefone']}")
        elif opcao == 3:
            return
        else:
            print("Opção inválida.")


def main():
    while True:
        print("\n=== LIOS Location ===")
        print("1 - Filmes\n2 - Clientes\n3 - Sair")
        opcao = ler_inteiro("Opção: ")
        if opcao == 1:
            listar_filmes()
        elif opcao == 2:
            area_clientes()
        elif opcao == 3:
            print("Obrigado por conhecer a LIOS Location!")
            break
        else:
            print("Opção inválida.")


if __name__ == "__main__":
    main()
