"""Visualizações de consulta do sistema acadêmico."""

from django.shortcuts import render
from django.views import View

from .models import (
    Area, Avaliacao, Cidade, Curso, Disciplina, DisciplinaCurso, Frequencia,
    Instituicao, Matricula, Ocorrencia, Ocupacao, Periodocurso, Pessoa,
    TipoAvaliacao, Turma,
)


class IndexView(View):
    def get(self, request):
        return render(request, "index.html")

    def post(self, request):
        pass


class PessoaView(View):
    def get(self, request):
        pessoas = Pessoa.objects.all()
        return render(request, "pessoa.html", {"pessoa": pessoas})

    def post(self, request):
        pass


class CidadeView(View):
    def get(self, request):
        cidades = Cidade.objects.all()
        return render(request, "cidade.html", {"cidade": cidades})

    def post(self, request):
        pass


class AreaView(View):
    def get(self, request):
        areas = Area.objects.all()
        return render(request, "area.html", {"area": areas})

    def post(self, request):
        pass


class TurmaView(View):
    def get(self, request):
        turmas = Turma.objects.all()
        return render(request, "turma.html", {"turma": turmas})

    def post(self, request):
        pass


class PeriodoView(View):
    def get(self, request):
        periodos = Periodocurso.objects.all()
        return render(request, "periodo.html", {"periododocurso": periodos})

    def post(self, request):
        pass


class OcupacaoView(View):
    def get(self, request):
        ocupacoes = Ocupacao.objects.all()
        return render(request, "ocupacao.html", {"ocupacao": ocupacoes})

    def post(self, request):
        pass


class TipoAvaliacaoView(View):
    def get(self, request):
        tipos_avaliacao = TipoAvaliacao.objects.all()
        return render(request, "tipoavalicao.html", {"tipoavaliacao": tipos_avaliacao})

    def post(self, request):
        pass


class InstituicaoView(View):
    def get(self, request):
        instituicoes = Instituicao.objects.all()
        return render(request, "instituicao.html", {"instituicao": instituicoes})

    def post(self, request):
        pass


class CursoView(View):
    def get(self, request):
        cursos = Curso.objects.all()
        return render(request, "curso.html", {"curso": cursos})

    def post(self, request):
        pass


class DisciplinaView(View):
    def get(self, request):
        disciplinas = Disciplina.objects.all()
        return render(request, "disciplina.html", {"disciplina": disciplinas})

    def post(self, request):
        pass


class DisciplinaCursoView(View):
    def get(self, request):
        disciplinas_curso = DisciplinaCurso.objects.all()
        return render(request, "disciplinacurso.html", {"disciplinacurso": disciplinas_curso})

    def post(self, request):
        pass


class AvaliacaoView(View):
    def get(self, request):
        avaliacoes = Avaliacao.objects.all()
        return render(request, "avaliacao.html", {"avaliacao": avaliacoes})

    def post(self, request):
        pass


class OcorrenciaView(View):
    def get(self, request):
        ocorrencias = Ocorrencia.objects.all()
        return render(request, "ocorrencia.html", {"ocorrencia": ocorrencias})

    def post(self, request):
        pass


class FrequenciaView(View):
    def get(self, request):
        frequencias = Frequencia.objects.all()
        return render(request, "frequencia.html", {"frequencia": frequencias})

    def post(self, request):
        pass


class MatriculaView(View):
    def get(self, request):
        matriculas = Matricula.objects.all()
        return render(request, "matricula.html", {"matricula": matriculas})

    def post(self, request):
        pass
