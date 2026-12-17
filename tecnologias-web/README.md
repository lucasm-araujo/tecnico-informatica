# Tecnologias Web

Projetos e atividades desenvolvidos entre 2022 e 2024 durante o curso Técnico em Informática do IFSULDEMINAS — Campus Muzambinho. A organização preserva a proposta educacional e os créditos encontrados nos trabalhos originais.

## Tecnologias utilizadas

HTML5, CSS3, JavaScript, JSON, PHP e MySQL/MariaDB. Os exemplos PHP foram preparados apenas para execução local; nenhuma configuração aponta para banco externo.

## Catálogo

| Categoria | Conteúdo | Autoria | GitHub Pages |
| --- | --- | --- | --- |
| [Atividades HTML e CSS](atividades-html-css/) | Animação com transições e formulário de inscrição. | Autoria não indicada nos arquivos originais; formulário proveniente do conjunto de Lucas Mendes e Otávio Augusto. | Sim |
| [Atividades JSON](atividades-json/) | Leitura assíncrona de um catálogo fictício de séries. | Lucas Mendes e Giselle Domingos | Sim |
| [Atividades PHP](atividades-php/) | Exercícios de fatorial, número primo, classes de carro e produto. | Lucas Mendes e Otávio Augusto | Não |
| [Cadastro de clientes e produtos](cadastro-clientes-produtos/) | Cadastro e listagem didáticos com PHP e MySQL/MariaDB local. | Lucas Mendes e Otávio Augusto | Não |
| Turismo Brasil | Não localizado nos arquivos disponíveis para esta curadoria. | — | — |

Os exercícios pequenos são descritos somente neste catálogo. O cadastro, por ser o projeto mais completo, possui [documentação própria](cadastro-clientes-produtos/README.md).

## Execução dos projetos estáticos

Na raiz do repositório, execute um servidor local, por exemplo:

```console
python -m http.server 8000
```

Depois, acesse `http://localhost:8000/tecnologias-web/`. Abrir a atividade JSON diretamente como arquivo pode bloquear a leitura do JSON; por isso, use o servidor local.

## Capturas de tela

As capturas devem ser armazenadas em `docs/screenshots/`. O ambiente desta revisão não disponibilizou um navegador conectado, portanto nenhuma captura foi criada e essa etapa permanece pendente.

## Observações de publicação

Somente `atividades-html-css` e `atividades-json` são integralmente compatíveis com GitHub Pages. Arquivos PHP exigem um servidor com interpretador PHP e, no caso do cadastro, MySQL/MariaDB local.
