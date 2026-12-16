"""Visualizações de consulta do sistema de biblioteca."""

from django.shortcuts import render
from django.views import View

from .models import Autor, Cidade, Editora, Emprestimo, Genero, Livro, Usuario


class IndexView(View):
    def get(self, request):
        return render(request, "index.html")

    def post(self, request):
        pass


class UsuarioView(View):
    def get(self, request):
        usuarios = Usuario.objects.all()
        return render(request, "usuario.html", {"usuario": usuarios})

    def post(self, request):
        pass


class GeneroView(View):
    def get(self, request):
        generos = Genero.objects.all()
        return render(request, "genero.html", {"genero": generos})

    def post(self, request):
        pass


class EditoraView(View):
    def get(self, request):
        editoras = Editora.objects.all()
        return render(request, "editora.html", {"editora": editoras})

    def post(self, request):
        pass


class AutorView(View):
    def get(self, request):
        autores = Autor.objects.all()
        return render(request, "autor.html", {"autor": autores})

    def post(self, request):
        pass


class LivroView(View):
    def get(self, request):
        livros = Livro.objects.all()
        return render(request, "livro.html", {"livros": livros})

    def post(self, request):
        pass


class EmprestimoView(View):
    def get(self, request):
        emprestimos = Emprestimo.objects.all()
        return render(request, "emprestimo.html", {"emprestimo": emprestimos})

    def post(self, request):
        pass


class CidadeView(View):
    def get(self, request):
        cidades = Cidade.objects.all()
        return render(request, "cidade.html", {"cidade": cidades})

    def post(self, request):
        pass
