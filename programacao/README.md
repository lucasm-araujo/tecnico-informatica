# Linguagem de Programação

Projetos desenvolvidos entre 2022 e 2024 nas disciplinas de Linguagem de Programação do curso Técnico em Informática do IFSULDEMINAS — Campus Muzambinho. Os códigos preservam as abordagens estruturada e orientada a objetos praticadas durante o curso.

## Linguagens e conceitos

- **Python 3.10 ou superior:** variáveis, condições, laços, funções, listas, dicionários, menus e classes;
- **C++17:** entrada e saída, funções, estruturas condicionais, repetição e coleções de tamanho fixo.

## Catálogo

| Projeto | Linguagem | Descrição | Autoria |
| --- | --- | --- | --- |
| [Confeitaria](python/confeitaria/) | Python | Caixa procedural com setores, produtos, totais e formas de pagamento. | Lucas Mendes e Otávio Goulart |
| [Locadora de filmes](python/locadora-filmes/) | Python | Versão inicial da LIOS Location, focada em listagens e consulta de clientes. | Lucas Mendes, Izabelly Ferreira, Otávio Goulart e Samarah Abdala |
| [Catálogo de filmes](python/catalogo-filmes/) | Python | Evolução da locadora com pesquisa, cadastros, disponibilidade e empréstimos em memória. | Lucas Mendes, Izabelly Ferreira, Otávio Goulart e Samarah Abdala |
| [Orientação a objetos](python/orientacao-a-objetos/) | Python | Exercício da classe `Filme`, com ativação, locação e devolução. | Não indicada no arquivo original |
| [Sistema de eventos](cpp/sistema-eventos/) | C++ | Orçamentos de casamento e comparação de cinco simulações. | Não indicada no arquivo original |

A locadora e o catálogo foram mantidos separadamente porque representam etapas e propostas diferentes. Nenhum projeto da categoria `jogos/` foi copiado.

## Execução geral

Os programas Python não usam dependências externas:

```console
python -I python/confeitaria/main.py
```

Substitua o caminho pelo projeto desejado. Para o projeto C++, consulte as [instruções próprias](cpp/sistema-eventos/README.md).

Todos os dados de clientes, telefones, filmes e autores fictícios usados nas demonstrações são exemplos. As informações pessoais presentes nas versões importadas foram removidas.
