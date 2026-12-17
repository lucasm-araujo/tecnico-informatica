"""Catálogo procedural com clientes, filmes e empréstimos em memória."""

FILMES = [
    {"id": 1, "titulo": "Horizonte Azul", "diretor": "Ana Exemplo", "ano": 2021, "genero": "Drama", "ativo": True},
    {"id": 2, "titulo": "Rota Estelar", "diretor": "Bruno Modelo", "ano": 2022, "genero": "Aventura", "ativo": True},
    {"id": 3, "titulo": "Código Secreto", "diretor": "Carla Teste", "ano": 2023, "genero": "Suspense", "ativo": True},
]
CLIENTES = [
    {"id": 1, "nome": "Cliente Exemplo", "telefone": "(00) 90000-0001"},
    {"id": 2, "nome": "Pessoa Fictícia", "telefone": "(00) 90000-0002"},
]
EMPRESTIMOS = []


def ler_inteiro(mensagem):
    try:
        return int(input(mensagem))
    except ValueError:
        return -1


def localizar(registros, codigo):
    return next((item for item in registros if item["id"] == codigo), None)


def listar_filmes(apenas_disponiveis=False):
    alugados = {emprestimo["filme_id"] for emprestimo in EMPRESTIMOS}
    for filme in FILMES:
        disponivel = filme["ativo"] and filme["id"] not in alugados
        if apenas_disponiveis and not disponivel:
            continue
        situacao = "disponível" if disponivel else "indisponível"
        print(f"{filme['id']} - {filme['titulo']} | {filme['genero']} | {situacao}")


def pesquisar_filmes():
    termo = input("Título, diretor ou gênero: ").strip().casefold()
    resultados = [
        filme
        for filme in FILMES
        if termo in filme["titulo"].casefold()
        or termo in filme["diretor"].casefold()
        or termo in filme["genero"].casefold()
    ]
    if not resultados:
        print("Nenhum filme encontrado.")
    for filme in resultados:
        print(f"{filme['id']} - {filme['titulo']} ({filme['ano']})")


def cadastrar_filme():
    novo_id = max((filme["id"] for filme in FILMES), default=0) + 1
    titulo = input("Título: ").strip()
    diretor = input("Diretor: ").strip()
    genero = input("Gênero: ").strip()
    ano = ler_inteiro("Ano: ")
    if not titulo or not diretor or not genero or ano < 1888:
        print("Dados inválidos; filme não cadastrado.")
        return
    FILMES.append({"id": novo_id, "titulo": titulo, "diretor": diretor, "ano": ano, "genero": genero, "ativo": True})
    print(f"Filme cadastrado com o código {novo_id}.")


def alterar_status_filme():
    filme = localizar(FILMES, ler_inteiro("Código do filme: "))
    if filme is None:
        print("Filme não encontrado.")
        return
    filme["ativo"] = not filme["ativo"]
    print("Filme ativado." if filme["ativo"] else "Filme desativado.")


def cadastrar_cliente():
    nome = input("Nome fictício: ").strip()
    telefone = input("Telefone fictício: ").strip()
    if not nome or not telefone:
        print("Dados inválidos; cliente não cadastrado.")
        return
    novo_id = max((cliente["id"] for cliente in CLIENTES), default=0) + 1
    CLIENTES.append({"id": novo_id, "nome": nome, "telefone": telefone})
    print(f"Cliente cadastrado com o código {novo_id}.")


def listar_clientes():
    for cliente in CLIENTES:
        print(f"{cliente['id']} - {cliente['nome']} - {cliente['telefone']}")


def alugar_filme():
    cliente = localizar(CLIENTES, ler_inteiro("Código do cliente: "))
    filme = localizar(FILMES, ler_inteiro("Código do filme: "))
    alugados = {emprestimo["filme_id"] for emprestimo in EMPRESTIMOS}
    if cliente is None or filme is None:
        print("Cliente ou filme não encontrado.")
    elif not filme["ativo"] or filme["id"] in alugados:
        print("Filme indisponível.")
    else:
        EMPRESTIMOS.append({"id": len(EMPRESTIMOS) + 1, "cliente_id": cliente["id"], "filme_id": filme["id"]})
        print("Empréstimo registrado.")


def devolver_filme():
    filme_id = ler_inteiro("Código do filme: ")
    emprestimo = next((item for item in EMPRESTIMOS if item["filme_id"] == filme_id), None)
    if emprestimo is None:
        print("Empréstimo não encontrado.")
    else:
        EMPRESTIMOS.remove(emprestimo)
        print("Devolução registrada.")


def menu_filmes():
    while True:
        print("\n1 - Listar\n2 - Pesquisar\n3 - Cadastrar\n4 - Ativar/desativar\n5 - Voltar")
        opcao = ler_inteiro("Opção: ")
        if opcao == 1:
            listar_filmes()
        elif opcao == 2:
            pesquisar_filmes()
        elif opcao == 3:
            cadastrar_filme()
        elif opcao == 4:
            alterar_status_filme()
        elif opcao == 5:
            return
        else:
            print("Opção inválida.")


def menu_emprestimos():
    while True:
        print("\n1 - Filmes disponíveis\n2 - Alugar\n3 - Devolver\n4 - Voltar")
        opcao = ler_inteiro("Opção: ")
        if opcao == 1:
            listar_filmes(apenas_disponiveis=True)
        elif opcao == 2:
            alugar_filme()
        elif opcao == 3:
            devolver_filme()
        elif opcao == 4:
            return
        else:
            print("Opção inválida.")


def main():
    while True:
        print("\n=== Catálogo de filmes ===")
        print("1 - Filmes\n2 - Listar clientes\n3 - Cadastrar cliente\n4 - Empréstimos\n5 - Sair")
        opcao = ler_inteiro("Opção: ")
        if opcao == 1:
            menu_filmes()
        elif opcao == 2:
            listar_clientes()
        elif opcao == 3:
            cadastrar_cliente()
        elif opcao == 4:
            menu_emprestimos()
        elif opcao == 5:
            print("Programa encerrado.")
            break
        else:
            print("Opção inválida.")


if __name__ == "__main__":
    main()
