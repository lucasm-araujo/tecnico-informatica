# Cadastro de clientes e produtos

Projeto didático de Lucas Mendes e Otávio Goulart para cadastrar e listar clientes e produtos. A revisão preserva o fluxo e a identidade visual simples do trabalho original, com melhorias de segurança e organização.

## Funcionalidades

- cadastro e listagem de clientes;
- cadastro e listagem de produtos;
- navegação central entre as páginas.

## Tecnologias

PHP 8, HTML5, CSS3 e MySQL/MariaDB. O projeto não é compatível com GitHub Pages porque depende de PHP e banco de dados.

## Execução local

1. Use um MySQL/MariaDB exclusivamente local e importe `banco-exemplo.sql`.
2. Copie `config.example.php` para `config.local.php` e substitua os valores fictícios pelas credenciais desse ambiente local. O arquivo local é ignorado pelo Git.
3. Na pasta do projeto, execute `php -S 127.0.0.1:8080`.
4. Acesse `http://127.0.0.1:8080/`.

Não use dados pessoais reais. O script SQL inclui somente dados fictícios e não realiza conexões externas.

## Validação pendente

Durante esta curadoria, o interpretador PHP e um navegador conectado não estavam disponíveis no ambiente. Por isso, a sintaxe e a execução dinâmica precisam ser confirmadas em uma máquina com PHP 8 e MySQL/MariaDB locais, e a captura real deve ser salva em `../docs/screenshots/cadastro-clientes-produtos.png`.
