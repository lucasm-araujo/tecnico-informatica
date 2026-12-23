"""Versão final original do caixa da Confeitaria da Esquina."""


def ler_inteiro(mensagem):
    """Lê códigos e opções sem encerrar o programa em entradas inválidas."""
    while True:
        try:
            return int(input(mensagem))
        except ValueError:
            print("Digite um número inteiro válido.")


def menu():
    print("=" * 60)
    print("\tBem-Vindo(a) a confeitaria da Esquina")
    print("=" * 60)
    print("\t\tMenu de opções")
    print("=" * 60)
    print("Compra          - 1")
    print("Saldo por setor - 2")
    print("Saldo Total     - 3")
    print("Pagamento       - 4")
    print("OBS: Pagamento finaliza o programa")
    print("=" * 60)


tot = 0
tot = float(tot)
vendafrios = 0
vendafrios = float(vendafrios)
valorvendafrios = 0
valorvendafrios = float(valorvendafrios)
vendapad = 0
vendapad = float(vendapad)
valorvendapad = 0
valorvendapad = float(valorvendapad)
vendaaco = 0
vendaaco = float(vendaaco)
valorvendaaco = 0
valorvendaaco = float(valorvendaaco)
vendabeb = 0
vendabeb = float(vendabeb)
valorvendabeb = 0
valorvendabeb = float(valorvendabeb)
maior = tot
toto = 0
toto = float(toto)


menu()

opcao = ler_inteiro("Por Favor digite sua opção:")

match opcao:
    case 1:
        print("=" * 60)
        print("Selecione seu setor para compra:")
        print("Frios     - 1")
        print("Padaria   - 2")
        print("Açogue    - 3")
        print("Bebidas   - 4")
        print("=" * 60)
        op2 = ler_inteiro("Digite o codigo do setor:")

        match op2:
            case 1:
                print("Bem vindo aos Frios!")
                print("=" * 60)
                print("Produtos:  Cod:  Preço:")
                print("Presunto    1    R$19,90Kg")
                print("Mussarela   2    R$32,90Kg")
                print("Salame      3    R$34,99Kg")
                print("Requeijão   4    R$8,00und")
                print("Danone      5    R$1,95und")
                print("=" * 60)
                print("\t\tPara Cancelar Digite 0")
                print("Para qualquer codigo diferente, o item não sera contabilizado!")
                print("=" * 60)
                cod = 1
                compra = 0
                cont = 0

                while cod != 0:
                    prod = 0
                    cod = ler_inteiro("Digite o Cod do produto:")
                    if cod == 1:
                        compra = float(compra)
                        compra = compra + 19.90
                        cont = cont + 1
                    elif cod == 2:
                        compra = float(compra)
                        compra = compra + 32.90
                        cont = cont + 1
                    elif cod == 3:
                        compra = float(compra)
                        compra = compra + 34.99
                        cont = cont + 1
                    elif cod == 4:
                        compra = float(compra)
                        compra = compra + 8
                        cont = cont + 1
                    elif cod == 5:
                        compra = float(compra)
                        compra = compra + 1.95
                        cont = cont + 1

                valorvendafrios = compra
                vendafrios = cont
                tot = tot + compra
            case 2:
                print("Bem vindo a Padaria!")
                print("=" * 60)
                print("Produtos:   Cod:  Preço:")
                print("Pão          1    R$0,93unid")
                print("Biscoito     2    R$3,90Kg")
                print("Bolo:cenoura 3    R$9,00unid")
                print("Bolo:fuba    4    R$11,00und")
                print("Rosca        5    R$8,99und")
                print("=" * 60)
                print("\t\tPara Cancelar Digite 0")
                print("Para qualquer codigo diferente, o item não sera contabilizado!")
                print("=" * 60)
                cod = 1
                compra = 0
                cont = 0

                while cod != 0:
                    prod = 0
                    cod = ler_inteiro("Digite o Cod do produto:")
                    if cod == 1:
                        compra = float(compra)
                        compra = compra + 0.93
                        cont = cont + 1
                    elif cod == 2:
                        compra = float(compra)
                        compra = compra + 3.90
                        cont = cont + 1
                    elif cod == 3:
                        compra = float(compra)
                        compra = compra + 9
                        cont = cont + 1
                    elif cod == 4:
                        compra = float(compra)
                        compra = compra + 11
                        cont = cont + 1
                    elif cod == 5:
                        compra = float(compra)
                        compra = compra + 8.99
                        cont = cont + 1

                valorvendapad = compra
                vendapad = cont
                tot = tot + compra

            case 3:
                print("Bem vindo a Açogue!")
                print("=" * 60)
                print("Produtos:        Cod:  Preço:")
                print("Coxa sobre coxa  1    R$18,99Kg")
                print("Picanha          2    R$43,90Kg")
                print("Linguiça porco   3    R$12,49Kg")
                print("Contra filé      4    R$29,00Kg")
                print("Pernil           5    R$25,99Kg")
                print("=" * 60)
                print("\t\tPara Cancelar Digite 0")
                print("Para qualquer codigo diferente, o item não sera contabilizado!")
                print("=" * 60)
                cod = 1
                compra = 0
                cont = 0

                while cod != 0:
                    prod = 0
                    cod = ler_inteiro("Digite o Cod do produto:")
                    if cod == 1:
                        compra = float(compra)
                        compra = compra + 18.99
                        cont = cont + 1
                    elif cod == 2:
                        compra = float(compra)
                        compra = compra + 43.90
                        cont = cont + 1
                    elif cod == 3:
                        compra = float(compra)
                        compra = compra + 12.49
                        cont = cont + 1
                    elif cod == 4:
                        compra = float(compra)
                        compra = compra + 29.00
                        cont = cont + 1
                    elif cod == 5:
                        compra = float(compra)
                        compra = compra + 25.99
                        cont = cont + 1

                valorvendaaco = compra
                vendaaco = cont
                tot = tot + compra

            case 4:
                print("Bem vindo as Bebidas!")
                print("=" * 60)
                print("Produtos:  Cod:  Preço:")
                print("Coca Cola   1    R$8.00und")
                print("Guarana     2    R$6.50und")
                print("Fanta       3    R$5.99und")
                print("Agua        4    R$1.20und")
                print("Cerveja     5    R$3.75und")
                print("=" * 60)
                print("\t\tPara Cancelar Digite 0")
                print("Para qualquer codigo diferente, o item não sera contabilizado!")
                print("=" * 60)
                cod = 1
                compra = 0
                cont = 0

                while cod != 0:
                    prod = 0
                    cod = ler_inteiro("Digite o Cod do produto:")
                    if cod == 1:
                        compra = float(compra)
                        compra = compra + 8.00
                        cont = cont + 1
                    elif cod == 2:
                        compra = float(compra)
                        compra = compra + 6.50
                        cont = cont + 1
                    elif cod == 3:
                        compra = float(compra)
                        compra = compra + 5.99
                        cont = cont + 1
                    elif cod == 4:
                        compra = float(compra)
                        compra = compra + 1.20
                        cont = cont + 1
                    elif cod == 5:
                        compra = float(compra)
                        compra = compra + 3.75
                        cont = cont + 1

                valorvendabeb = compra
                vendabeb = cont
                tot = tot + compra

            case _:
                print("Setor Inválido!")

    case 2:
        print("O saldo do setor Frios é:  R$0,00")
        print("O saldo do setor Padaria é:R$0,00")
        print("O saldo do setor Açougue é:R$0,00")
        print("O saldo do setor Bebidas é:R$0,00")
    case 3:
        if tot > maior:
            maior = tot

        toto = toto + tot
        print("O saldo em Caixa da empresa é: R${:.2f}".format(toto))
        print("A maior venda foi:R${:.2f}".format(maior))
    case 4:
        print("=" * 60)
        print("\t\tNota Fiscal")
        print("-" * 60)
        print("\tVocê Gastou R$0,00 em nossa padaria")
        print("                                   ")
        print("\tGasto total: R$0,00")
        print("=" * 60)

menu()
opcao3 = ler_inteiro("Por Favor digite sua opção:")
while opcao3 != 4:
    match opcao3:
        case 1:
            print("=" * 60)
            print("Selecione seu setor para compra:")
            print("=" * 60)
            print("Frios     - 1")
            print("Padaria   - 2")
            print("Açogue    - 3")
            print("Bebidas   - 4")
            print("=" * 60)
            op4 = ler_inteiro("Digite o codigo do setor:")
            match op4:
                case 1:
                    print("Bem vindo aos Frios!")
                    print("=" * 60)
                    print("Produtos:  Cod:  Preço:")
                    print("Presunto    1    R$19,90Kg")
                    print("Mussarela   2    R$32,90Kg")
                    print("Salame      3    R$34,99Kg")
                    print("Requeijão   4    R$8,00und")
                    print("Danone      5    R$1,95und")
                    print("=" * 60)
                    print("\t\tPara Cancelar Digite 0")
                    print("Para qualquer codigo diferente, o item não sera contabilizado!")
                    print("=" * 60)
                    cod = 1
                    compra = 0
                    cont = 0

                    while cod != 0:
                        prod = 0
                        cod = ler_inteiro("Digite o Cod do produto:")
                        if cod == 1:
                            compra = float(compra)
                            compra = compra + 19.90
                            cont = cont + 1
                        elif cod == 2:
                            compra = float(compra)
                            compra = compra + 32.90
                            cont = cont + 1
                        elif cod == 3:
                            compra = float(compra)
                            compra = compra + 34.99
                            cont = cont + 1
                        elif cod == 4:
                            compra = float(compra)
                            compra = compra + 8
                            cont = cont + 1
                        elif cod == 5:
                            compra = float(compra)
                            compra = compra + 1.95
                            cont = cont + 1

                    valorvendafrios = compra
                    vendafrios = cont
                    tot = tot + compra
                case 2:
                    print("Bem vindo a Padaria!")
                    print("=" * 60)
                    print("Produtos:   Cod:  Preço:")
                    print("Pão          1    R$0,93unid")
                    print("Biscoito     2    R$3,90Kg")
                    print("Bolo:cenoura 3    R$9,00unid")
                    print("Bolo:fuba    4    R$11,00und")
                    print("Rosca        5    R$8,99und")
                    print("=" * 60)
                    print("\t\tPara Cancelar Digite 0")
                    print("Para qualquer codigo diferente, o item não sera contabilizado!")
                    print("=" * 60)
                    cod = 1
                    compra = 0
                    cont = 0

                    while cod != 0:
                        prod = 0
                        cod = ler_inteiro("Digite o Cod do produto:")
                        if cod == 1:
                            compra = float(compra)
                            compra = compra + 0.93
                            cont = cont + 1
                        elif cod == 2:
                            compra = float(compra)
                            compra = compra + 3.90
                            cont = cont + 1
                        elif cod == 3:
                            compra = float(compra)
                            compra = compra + 9
                            cont = cont + 1
                        elif cod == 4:
                            compra = float(compra)
                            compra = compra + 11
                            cont = cont + 1
                        elif cod == 5:
                            compra = float(compra)
                            compra = compra + 8.99
                            cont = cont + 1

                    valorvendapad = compra
                    vendapad = cont
                    tot = tot + compra

                case 3:
                    print("Bem vindo a Açogue!")
                    print("=" * 60)
                    print("Produtos:        Cod:  Preço:")
                    print("Coxa sobre coxa  1    R$18,99Kg")
                    print("Picanha          2    R$43,90Kg")
                    print("Linguiça porco   3    R$12,49Kg")
                    print("Contra filé      4    R$29,00Kg")
                    print("Pernil           5    R$25,99Kg")
                    print("=" * 60)
                    print("\t\tPara Cancelar Digite 0")
                    print("Para qualquer codigo diferente, o item não sera contabilizado!")
                    print("=" * 60)
                    cod = 1
                    compra = 0
                    cont = 0

                    while cod != 0:
                        prod = 0
                        cod = ler_inteiro("Digite o Cod do produto:")
                        if cod == 1:
                            compra = float(compra)
                            compra = compra + 18.99
                            cont = cont + 1
                        elif cod == 2:
                            compra = float(compra)
                            compra = compra + 43.90
                            cont = cont + 1
                        elif cod == 3:
                            compra = float(compra)
                            compra = compra + 12.49
                            cont = cont + 1
                        elif cod == 4:
                            compra = float(compra)
                            compra = compra + 29.00
                            cont = cont + 1
                        elif cod == 5:
                            compra = float(compra)
                            compra = compra + 25.99
                            cont = cont + 1

                    valorvendaaco = compra
                    vendaaco = cont
                    tot = tot + compra

                case 4:
                    print("Bem vindo as Bebidas!")
                    print("=" * 60)
                    print("Produtos:  Cod:  Preço:")
                    print("Coca Cola   1    R$8.00und")
                    print("Guarana     2    R$6.50und")
                    print("Fanta       3    R$5.99und")
                    print("Agua        4    R$1.20und")
                    print("Cerveja     5    R$3.75und")
                    print("=" * 60)
                    print("\t\tPara Cancelar Digite 0")
                    print("Para qualquer codigo diferente, o item não sera contabilizado!")
                    print("=" * 60)
                    cod = 1
                    compra = 0
                    cont = 0

                    while cod != 0:
                        prod = 0
                        cod = ler_inteiro("Digite o Cod do produto:")
                        if cod == 1:
                            compra = float(compra)
                            compra = compra + 8.00
                            cont = cont + 1
                        elif cod == 2:
                            compra = float(compra)
                            compra = compra + 6.50
                            cont = cont + 1
                        elif cod == 3:
                            compra = float(compra)
                            compra = compra + 5.99
                            cont = cont + 1
                        elif cod == 4:
                            compra = float(compra)
                            compra = compra + 1.20
                            cont = cont + 1
                        elif cod == 5:
                            compra = float(compra)
                            compra = compra + 3.75
                            cont = cont + 1

                    valorvendabeb = compra
                    vendabeb = cont
                    tot = tot + compra

                case _:
                    print("Setor Inválido!")
        case 2:
            print("O saldo do setor frios é:  R$ {:.2f}".format(valorvendafrios))
            print("Foram Vendidos:", vendafrios, "produtos")

            print("O saldo do setor Padaria é:R$ {:.2f}".format(valorvendapad))
            print("Foram Vendidos:", vendapad, "produtos")

            print("O saldo do setor Açougue é:R$ {:.2f}".format(valorvendaaco))
            print("Foram Vendidos:", vendaaco, "produtos")

            print("O saldo do setor Bebidas é:R$ {:.2f}".format(valorvendabeb))
            print("Foram Vendidos:", vendabeb, "produtos")
        case 3:
            if tot > maior:
                maior = tot

            toto = toto + tot
            print("O saldo em Caixa da empresa é: R${:.2f}".format(toto))
            print("A maior venda foi:R${:.2f}".format(maior))

    menu()
    opcao3 = ler_inteiro("Por Favor digite sua opção:")
totp = vendafrios + vendapad + vendaaco + vendabeb
vista = tot - (tot * 0.05)
cred = tot + (tot * 0.02)

print("=" * 60)
print("Selecione seu meio de pagamento")
print("A vista/PIX -5%  - 1")
print("Credito =2%  - 2")
print("=" * 60)
opcao4 = ler_inteiro("Por Favor digite sua opção de pagamento:")
match opcao4:
    case 1:
        print("=" * 60)
        print("\t\tNota Fiscal")
        print("-" * 60)
        print("\tGasto total a vista: R${:.2f}".format(vista))
        print("Você comprou", totp, "produtos")
        print("=" * 60)
        print("\t\tATÉ A PRÓXIMA :)")
        print("=" * 60)

    case 2:
        print("=" * 60)
        print("\t\tNota Fiscal")
        print("-" * 60)
        print("\tGasto total no credito: R${:.2f}".format(cred))
        print("Você comprou", totp, "produtos")
        print("=" * 60)
        print("\t\tATÉ A PRÓXIMA :)")
        print("=" * 60)
