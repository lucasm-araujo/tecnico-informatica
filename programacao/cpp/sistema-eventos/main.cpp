#include <array>
#include <iostream>
#include <limits>
#include <string>
#include <utility>

using Resultado = std::array<int, 2>;  // valor total e quantidade de itens

int lerOpcao(const std::string& mensagem, int minimo, int maximo) {
    int valor;
    while (true) {
        std::cout << mensagem;
        if (std::cin >> valor && valor >= minimo && valor <= maximo) {
            return valor;
        }
        std::cout << "Opção inválida. Tente novamente.\n";
        std::cin.clear();
        std::cin.ignore(std::numeric_limits<std::streamsize>::max(), '\n');
    }
}

Resultado calcularCasamento() {
    std::cout << "\n=== Planos de casamento ===\n"
              << "1 - Personalizado\n"
              << "2 - Plano A: R$ 80.430\n"
              << "3 - Plano B: R$ 49.670\n";

    int plano = lerOpcao("Plano: ", 1, 3);
    if (plano == 2) {
        return {80430, 7};
    }
    if (plano == 3) {
        return {49670, 7};
    }

    const std::array<std::pair<std::string, int>, 3> itens = {{
        {"Decoração", 8500},
        {"Comida", 23000},
        {"Local", 5000},
    }};

    int subtotal = 0;
    int quantidade = 0;
    for (const auto& [nome, preco] : itens) {
        int resposta = lerOpcao("Deseja " + nome + "? (1 - sim, 2 - não): ", 1, 2);
        if (resposta == 1) {
            subtotal += preco;
            quantidade++;
        }
    }

    // A atividade original aplica uma taxa de 5% ao plano personalizado.
    int total = static_cast<int>(subtotal * 1.05);
    return {total, quantidade};
}

Resultado solicitarEvento() {
    std::cout << "\n=== Sistema de eventos ===\n"
              << "1 - Casamento\n"
              << "2 - Festa de 15 anos (indisponível)\n"
              << "3 - Formatura (indisponível)\n"
              << "4 - Aniversário (indisponível)\n";

    while (true) {
        int evento = lerOpcao("Evento: ", 1, 4);
        if (evento == 1) {
            return calcularCasamento();
        }
        std::cout << "Esse tipo de evento ainda não está disponível.\n";
    }
}

int main() {
    constexpr int quantidadeEventos = 5;
    std::array<Resultado, quantidadeEventos> resultados{};

    for (int indice = 0; indice < quantidadeEventos; indice++) {
        std::cout << "\nOrçamento " << indice + 1 << " de " << quantidadeEventos << "\n";
        resultados[indice] = solicitarEvento();
    }

    int indiceMaisCaro = 0;
    int indiceMaisBarato = 0;
    int indiceMaisItens = 0;
    for (int indice = 1; indice < quantidadeEventos; indice++) {
        if (resultados[indice][0] > resultados[indiceMaisCaro][0]) {
            indiceMaisCaro = indice;
        }
        if (resultados[indice][0] < resultados[indiceMaisBarato][0]) {
            indiceMaisBarato = indice;
        }
        if (resultados[indice][1] > resultados[indiceMaisItens][1]) {
            indiceMaisItens = indice;
        }
    }

    std::cout << "\n=== Resumo ===\n"
              << "Maior quantidade de itens: orçamento " << indiceMaisItens + 1
              << " (" << resultados[indiceMaisItens][1] << ")\n"
              << "Mais caro: orçamento " << indiceMaisCaro + 1
              << " (R$ " << resultados[indiceMaisCaro][0] << ")\n"
              << "Mais barato: orçamento " << indiceMaisBarato + 1
              << " (R$ " << resultados[indiceMaisBarato][0] << ")\n";
    return 0;
}
