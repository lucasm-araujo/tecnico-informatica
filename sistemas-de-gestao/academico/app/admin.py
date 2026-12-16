from django.contrib import admin

from .models import (
    Area,
    Avaliacao,
    Cidade,
    Curso,
    Disciplina,
    DisciplinaCurso,
    Frequencia,
    Instituicao,
    Matricula,
    Ocorrencia,
    Ocupacao,
    Periodocurso,
    Pessoa,
    TipoAvaliacao,
    Turma,
)

admin.site.register(Cidade)
admin.site.register(Area)
admin.site.register(Turma)
admin.site.register(Periodocurso)
admin.site.register(Ocupacao)
admin.site.register(TipoAvaliacao)
admin.site.register(Instituicao)
admin.site.register(Pessoa)
admin.site.register(Curso)
admin.site.register(Disciplina)
admin.site.register(DisciplinaCurso)
admin.site.register(Ocorrencia)
admin.site.register(Avaliacao)
admin.site.register(Frequencia)
admin.site.register(Matricula)
