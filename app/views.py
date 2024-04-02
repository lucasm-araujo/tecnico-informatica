from django.shortcuts import render,redirect,get_object_or_404
from .models import *
from django.views import View
from django.contrib import messages
# Create your views here.

class IndexView(View):
    def get(self, request):
        return render(request, 'index.html')
    def post(self, request):
        pass

class PessoaView(View):
    def get(self, request):
        pessoa = Pessoa.objects.all()
        return render(request, 'pessoa.html',{'pessoa': pessoa})
    def post(self, request):
        pass

class CidadeView(View):
    def get(self, request):
        cidade = Cidade.objects.all()
        return render(request, 'cidade.html', {'cidade': cidade})
    def post(self, request):
        pass

class AreaView(View):
    def get(self, request):
        area = Area.objects.all()
        return render(request, 'area.html', {'area': area})
    def post(self, request):
        pass

class TurmaView(View):
    def get(self, request):
        turma = Turma.objects.all()
        return render(request, 'turma.html', {'turma': turma})
    def post(self, request):
        pass

class PeriodoView(View):
    def get(self, request):
        periododocurso = Periodocurso.objects.all()
        return render(request, 'periodo.html', {'periododocurso':periododocurso})
    def post(self, request):
        pass
class OcupacaoView(View):
    def get(self, request):
        ocupacao = Ocupacao.objects.all()
        return render(request, 'ocupacao.html', {'ocupacao': ocupacao})
    def post(self, request):
        pass
class TipoAvaliacaoView(View):
    def get(self, request):
        tipoavaliacao = TipoAvaliacao.objects.all()
        return render(request, 'tipoavalicao.html', {'tipoavaliacao': tipoavaliacao})
    def post(self, request):
        pass
class InstituicaoView(View):
    def get(self, request):
        instituicao = Instituicao.objects.all()
        return render(request, 'instituicao.html', {'instituicao': instituicao})
    def post(self, request):
        pass
class CursoView(View):
    def get(self, request):
        curso = Curso.objects.all()
        return render(request, 'curso.html', {'curso': curso})
    def post(self, request):
        pass
class DisciplinaView(View):
    def get(self, request):
        disciplina = Disciplina.objects.all()
        return render(request, 'disciplina.html', {'disciplina': disciplina})
    def post(self, request):
        pass
class DisciplinaCursoView(View):
    def get(self, request):
        disciplinacurso = DisciplinaCurso.objects.all()
        return render(request, 'disciplinacurso.html', {'disciplinacurso': disciplinacurso})
    def post(self, request):
        pass

class AvaliacaoView(View):
    def get(self, request):
        avaliacao = Avaliacao.objects.all()
        return render(request, 'avaliacao.html', {'avaliacao': avaliacao})
    def post(self, request):
        pass

class OcorrenciaView(View):
    def get(self, request):
        ocorrencia = Ocorrencia.objects.all()
        return render(request, 'ocorrencia.html', {'ocorrencia': ocorrencia})
    def post(self, request):
        pass

class FrequenciaView(View):
    def get(self, request):
        frequencia = Frequencia.objects.all()
        return render(request, 'frequencia.html', {'frequencia': frequencia})
    def post(self, request):
        pass
class MatriculaView(View):
    def get(self, request):
        matricula = Matricula.objects.all()
        return render(request, 'matricula.html', {'matricula': matricula})
    def post(self, request):
        pass


