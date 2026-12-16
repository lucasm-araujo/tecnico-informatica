# Sistema de biblioteca

Sistema de consulta de acervo e acompanhamento de empréstimos registrados. Projeto educacional desenvolvido durante o curso Técnico em Informática do IFSULDEMINAS — Campus Muzambinho, entre 2022 e 2024.

## Funcionalidades

- Consulta de livros, autores, editoras, gêneros e cidades.
- Listagem de leitores e dos empréstimos cadastrados na página **Reserva** (`/reserva/`).
- Cadastro e manutenção do acervo, dos leitores e dos empréstimos pelo painel administrativo do Django.

## Tecnologias

Python, Django 5.2 LTS, SQLite, templates HTML do Django e Bootstrap 4.5.2 com jQuery e Popper.

## Execução local

Use Python 3.11 (versão usada na validação), `pip`, `venv` e um navegador. A instalação das dependências e o carregamento do Bootstrap pela CDN precisam de acesso à internet.

Na pasta deste projeto, execute no PowerShell:

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
$env:DJANGO_SECRET_KEY = .\.venv\Scripts\python.exe -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"
.\.venv\Scripts\python.exe manage.py migrate
.\.venv\Scripts\python.exe manage.py runserver
```

No Linux ou macOS, use `.venv/bin/python` como executável do ambiente e defina a chave com `export DJANGO_SECRET_KEY="$(.venv/bin/python -c 'from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())')"`.

Abra [http://127.0.0.1:8000/](http://127.0.0.1:8000/). Para acessar [/admin/](http://127.0.0.1:8000/admin/), execute `manage.py createsuperuser` com o Python do ambiente em um terminal configurado e use a conta criada.

### Variáveis de ambiente

O [arquivo de exemplo](.env.example) é uma referência. O projeto lê as variáveis do terminal e não carrega arquivos `.env` automaticamente.

| Variável | Uso |
| --- | --- |
| `DJANGO_SECRET_KEY` | Obrigatória. Gere uma chave local e mantenha seu valor em sigilo. |
| `DJANGO_DEBUG` | Opcional. O padrão é `True`, adequado à execução local. |
| `DJANGO_ALLOWED_HOSTS` | Opcional. Lista de hosts separada por vírgulas. Com o modo de depuração ativo e a lista vazia, o Django permite os hosts locais padrão. |

### Banco de dados

O comando `migrate` aplica as migrações ao arquivo SQLite `db_local.sqlite3`, criado na pasta do projeto se ainda não existir. Use o painel administrativo para inserir dados fictícios. O arquivo local fica fora do controle de versão.

A página `/leitor/` exibe CPF e e-mail sem exigir login. Use somente dados fictícios.

## Capturas de tela

Interfaces executadas localmente com dados fictícios.

![Listagem de livros com registros fictícios](docs/screenshots/livros.png)

![Listagem de empréstimos com registros fictícios](docs/screenshots/emprestimos.png)
