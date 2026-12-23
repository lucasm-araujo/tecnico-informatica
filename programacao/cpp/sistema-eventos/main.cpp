#include <locale.h>
#include <stdio.h>

#include <iostream>
#include <limits>
#include <string>

using namespace std;
int comparacao[2];

int lerOpcao(const string& mensagem, int minimo, int maximo) {
  int valor;
  while (true) {
    cout << mensagem;
    if (cin >> valor && valor >= minimo && valor <= maximo) {
      return valor;
    }
    cout << "Opção inválida. Tente novamente.\n";
    cin.clear();
    cin.ignore(numeric_limits<streamsize>::max(), '\n');
  }
}

void Casamento() {
  int plano;
  int precoTotal = 0, qntdItens = 0;

  // interface
  cout << "\t\t\t\t\tCasamento\n"
          "\t\t\t\t\t---------------------------------------------\n"
          "\t\t\t\t\t| Plano A                 Plano B            |\n"
          "\t\t\t\t\t| Decoração - R$9500      Decoração  - R$7500|\n"
          "\t\t\t\t\t| Comida - R$26.400       Comida  - R$22.950 |\n"
          "\t\t\t\t\t| Fotos - R$5000          Fotos  -  R$2500   |\n"
          "\t\t\t\t\t| Música - R$9000         Música - R$4800    |\n"
          "\t\t\t\t\t| Roupas - R$11000        Roupas  - R$5500   |\n"
          "\t\t\t\t\t| Cerimonial - R$3200     Cerimonial - R$2805|\n"
          "\t\t\t\t\t| Local - R$7000          Local  - R$1500    |\n"
          "\t\t\t\t\t|                                            |\n"
          "\t\t\t\t\t| Total: R$76.600         Total: R$47.305    |\n"
          "\t\t\t\t\t|                                            |\n"
          "\t\t\t\t\t| obs: Cobramos uma taxa de 5% sobre o total.|\n"
          "\t\t\t\t\t|                                            |\n"
          "\t\t\t\t\t| Total: R$80.430        Total: R$49.670     |\n"
          "\t\t\t\t\t|                                            |\n"
          "\t\t\t\t\t| Para um plano personalizado digite 1       |\n"
          "\t\t\t\t\t| Para o plano A digite 2                    |\n"
          "\t\t\t\t\t| Para o plano B digite 3                    |\n"
          "\t\t\t\t\t---------------------------------------------\n"
          "\t\t\t\t\t  Digite o plano desejado:  ";
  plano = lerOpcao("", 1, 3);
  cout << "" << endl;
  switch (plano) {
    case 1:
      cout << "você deseja decoração? (1 para sim, 2 para não)" << endl;
      plano = lerOpcao("", 1, 2);
      if (plano == 1) {
        qntdItens++;
        precoTotal += 8500;
      }
      cout << "você deseja comida? (1 para sim, 2 para não)" << endl;
      plano = lerOpcao("", 1, 2);
      if (plano == 1) {
        qntdItens++;
        precoTotal += 23000;
      }
      cout << "você deseja um local? (1 para sim, 2 para não)" << endl;
      plano = lerOpcao("", 1, 2);
      if (plano == 1) {
        qntdItens++;
        precoTotal += 5000;
      }
      precoTotal = static_cast<int>(precoTotal * 1.05);
      break;

    case 2:
      precoTotal = 80430;
      qntdItens = 7;
      break;

    case 3:
      precoTotal = 49670;
      qntdItens = 7;
  }

  comparacao[0] = precoTotal;
  comparacao[1] = qntdItens;
}

void eventos() {
  int event;

  setlocale(LC_ALL, "Portuguese");
  printf("\t\t\t\t\t-----------------------------------------\n");
  printf("\t\t\t\t\t|   Opções de eventos:                  |\n");
  printf("\t\t\t\t\t-----------------------------------------\n");
  printf("\t\t\t\t\t|   (apenas casamento está disponível)  |\n");
  printf("\t\t\t\t\t-----------------------------------------\n");
  printf("\t\t\t\t\t| 1 - Casamento                         |\n");
  printf("\t\t\t\t\t| 2 - Festa de 15 anos(debutante)       |\n");
  printf("\t\t\t\t\t| 3 - Formatura                         |\n");
  printf("\t\t\t\t\t| 4 - Aniversário                       |\n");
  printf("\t\t\t\t\t-----------------------------------------\n");

  do {
    event = lerOpcao("Escolha seu tipo de evento: ", 1, 4);
    switch (event) {
      case 1:
        Casamento();

        break;
      case 2:
        cout << "Esse tipo de evento ainda não está disponível.\n";
        break;
      case 3:
        cout << "Esse tipo de evento ainda não está disponível.\n";
        break;
      case 4:
        cout << "Esse tipo de evento ainda não está disponível.\n";
        break;
      default:
        cout << "essa opção não existe! \n";
        break;
    }
  } while (event != 1);
}

int main() {
  int maior[2], menor[2], mais[2];

  eventos();
  maior[0] = comparacao[0];
  menor[0] = comparacao[0];
  mais[0] = comparacao[1];
  maior[1] = 1;
  menor[1] = 1;
  mais[1] = 1;

  eventos();
  if (comparacao[0] > maior[0]) {
    maior[0] = comparacao[0];
    maior[1] = 2;
  } else if (comparacao[0] < menor[0]) {
    menor[0] = comparacao[0];
    menor[1] = 2;
  } else if (comparacao[1] > mais[0]) {
    mais[0] = comparacao[1];
    mais[1] = 2;
  }

  eventos();
  if (comparacao[0] > maior[0]) {
    maior[0] = comparacao[0];
    maior[1] = 3;
  } else if (comparacao[0] < menor[0]) {
    menor[0] = comparacao[0];
    menor[1] = 3;
  } else if (comparacao[1] > mais[0]) {
    mais[0] = comparacao[1];
    mais[1] = 3;
  }

  eventos();
  if (comparacao[0] > maior[0]) {
    maior[0] = comparacao[0];
    maior[1] = 4;
  } else if (comparacao[0] < menor[0]) {
    menor[0] = comparacao[0];
    menor[1] = 4;
  } else if (comparacao[1] > mais[0]) {
    mais[0] = comparacao[1];
    mais[1] = 4;
  }

  eventos();
  if (comparacao[0] > maior[0]) {
    maior[0] = comparacao[0];
    maior[1] = 5;
  } else if (comparacao[0] < menor[0]) {
    menor[0] = comparacao[0];
    menor[1] = 5;

  } else if (comparacao[1] > mais[0]) {
    mais[0] = comparacao[1];
    mais[1] = 5;
  }

  cout << "" << endl;
  cout << "o com mais itens: evento " << mais[1] << " ,que teve: " << mais[0]
       << endl;
  cout << "o mais caro: evento " << maior[1] << " ,que custou: " << maior[0]
       << endl;
  cout << "o mais barato foi o: evento " << menor[1]
       << " ,que custou: " << menor[0] << endl;
  return 0;
}
