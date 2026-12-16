"""Visualizações de consulta da loja."""

from django.shortcuts import render
from django.views import View

from .models import Produto


class IndexView(View):
    def get(self, request):
        produtos = Produto.objects.all()
        return render(request, "index.html", {"produtos": produtos})

    def post(self, request):
        pass
