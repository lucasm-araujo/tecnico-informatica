# Sistema de biblioteca

## Execução local

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
$env:DJANGO_SECRET_KEY = "uma-chave-local-segura"
python manage.py migrate
python manage.py runserver
```

As variáveis opcionais `DJANGO_DEBUG` e `DJANGO_ALLOWED_HOSTS` estão documentadas
em `.env.example`. O banco local `db_local.sqlite3` não deve ser versionado.
