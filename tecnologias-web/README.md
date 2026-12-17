# Tecnologias Web

Projetos e atividades desenvolvidos entre 2022 e 2024 durante o curso Técnico em Informática do IFSULDEMINAS — Campus Muzambinho. A organização preserva a proposta educacional e os créditos encontrados nos trabalhos originais.

## Tecnologias utilizadas

HTML5, CSS3, JavaScript, JSON, PHP e MySQL/MariaDB. Os exemplos PHP foram preparados apenas para execução local; nenhuma configuração aponta para banco externo.

## Catálogo

| Categoria | Conteúdo | Autoria | GitHub Pages |
| --- | --- | --- | --- |
| [L&I Turismos](turismo-brasil/) | Site acadêmico de turismo pelo Brasil, com apresentação, pacotes, região Sudeste e contato demonstrativo. | Lucas Mendes e Izabelly Ferreira | Sim, exceto por conteúdo externo sujeito a disponibilidade |
| [Atividades HTML e CSS](atividades-html-css/) | Animação com transições e formulário de inscrição. | Autoria não indicada nos arquivos originais; formulário proveniente do conjunto de Lucas Mendes e Otávio Augusto. | Sim |
| [Atividades JSON](atividades-json/) | Leitura assíncrona de um catálogo fictício de séries. | Lucas Mendes e Giselle Domingos | Sim |
| [Atividades PHP](atividades-php/) | Exercícios de fatorial, número primo, classes de carro e produto. | Lucas Mendes e Otávio Augusto | Não |
| [Cadastro de clientes e produtos](cadastro-clientes-produtos/) | Cadastro e listagem didáticos com PHP e MySQL/MariaDB local. | Lucas Mendes e Otávio Augusto | Não |

Os exercícios pequenos são descritos somente neste catálogo. Os projetos completos possuem documentação própria: [L&I Turismos](turismo-brasil/README.md), [atividade JSON](atividades-json/README.md) e [cadastro de clientes e produtos](cadastro-clientes-produtos/README.md).

## Execução dos projetos estáticos

Na raiz do repositório, execute um servidor local, por exemplo:

```console
python -m http.server 8000
```

Depois, acesse `http://localhost:8000/tecnologias-web/`. Abrir a atividade JSON diretamente como arquivo pode bloquear a leitura do JSON; por isso, use o servidor local.

## Capturas de tela

As capturas devem ficar em `docs/screenshots/` dentro de cada projeto documentado. A geração permanece pendente porque o navegador automatizado não estava disponível no ambiente desta revisão.

## Observações de publicação

`turismo-brasil`, `atividades-html-css` e `atividades-json` são compatíveis com GitHub Pages. O mapa incorporado do L&I depende de um serviço externo. Arquivos PHP exigem um servidor com interpretador PHP e, no caso do cadastro, MySQL/MariaDB local.
