"""Simulação procedural de vendas de uma confeitaria."""

PRODUTOS = {
    "Frios": {1: ("Presunto", 19.90), 2: ("Mussarela", 32.90), 3: ("Salame", 34.99), 4: ("Requeijão", 8.00), 5: ("Iogurte", 1.95)},
    "Padaria": {1: ("Pão francês", 0.75), 2: ("Pão de queijo", 3.90), 3: ("Bolo", 9.00), 4: ("Rosca", 11.00), 5: ("Broa", 8.99)},
    "Açougue": {1: ("Coxa e sobrecoxa", 18.99), 2: ("Picanha", 43.90), 3: ("Linguiça", 12.49), 4: ("Contrafilé", 29.00), 5: ("Pernil", 25.99)},
    "Bebidas": {1: ("Refrigerante de cola", 8.00), 2: ("Refrigerante de guaraná", 6.50), 3: ("Refrigerante de laranja", 5.99), 4: ("Água", 1.20), 5: ("Cerveja sem álcool", 3.75)},
}


def ler_inteiro(mensagem):
    """Solicita um inteiro sem encerrar o programa em caso de erro."""
    while True:
        try:
            return int(input(mensagem))
        except ValueError:
            print("Digite um número inteiro válido.")


def realizar_compra(totais, quantidades):
    setores = list(PRODUTOS)
    for indice, setor in enumerate(setores, start=1):
        print(f"{indice} - {setor}")
    codigo_setor = ler_inteiro("Setor: ")
    if codigo_setor not in range(1, len(setores) + 1):
        print("Setor inválido.")
        return

    setor = setores[codigo_setor - 1]
    for codigo, (nome, preco) in PRODUTOS[setor].items():
        print(f"{codigo} - {nome}: R$ {preco:.2f}")
    print("0 - Encerrar compra neste setor")

    while True:
        codigo = ler_inteiro("Código do produto: ")
        if codigo == 0:
            break
        if codigo not in PRODUTOS[setor]:
            print("Produto inválido.")
            continue
        nome, preco = PRODUTOS[setor][codigo]
        totais[setor] += preco
        quantidades[setor] += 1
        print(f"{nome} adicionado.")


def exibir_saldos(totais, quantidades):
    for setor in PRODUTOS:
        print(f"{setor}: R$ {totais[setor]:.2f} ({quantidades[setor]} itens)")


def finalizar_pagamento(total, quantidade):
    print("1 - À vista/PIX: 5% de desconto")
    print("2 - Crédito: 2% de acréscimo")
    forma = ler_inteiro("Forma de pagamento: ")
    if forma == 1:
        valor_final, descricao = total * 0.95, "à vista"
    elif forma == 2:
        valor_final, descricao = total * 1.02, "no crédito"
    else:
        print("Forma inválida; pagamento não concluído.")
        return False
    print("\n=== Nota fiscal ===")
    print(f"Pagamento {descricao}: R$ {valor_final:.2f}")
    print(f"Quantidade de itens: {quantidade}")
    return True


def main():
    totais = {setor: 0.0 for setor in PRODUTOS}
    quantidades = {setor: 0 for setor in PRODUTOS}
    while True:
        print("\n=== Confeitaria da Esquina ===")
        print("1 - Compra\n2 - Saldo por setor\n3 - Saldo total\n4 - Pagamento e saída")
        opcao = ler_inteiro("Opção: ")
        if opcao == 1:
            realizar_compra(totais, quantidades)
        elif opcao == 2:
            exibir_saldos(totais, quantidades)
        elif opcao == 3:
            print(f"Saldo total: R$ {sum(totais.values()):.2f}")
        elif opcao == 4:
            if finalizar_pagamento(sum(totais.values()), sum(quantidades.values())):
                print("Até a próxima!")
                break
        else:
            print("Opção inválida.")


if __name__ == "__main__":
    main()
