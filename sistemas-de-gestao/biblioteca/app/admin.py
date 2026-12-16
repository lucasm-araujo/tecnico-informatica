from django.contrib import admin

from .models import Autor, Cidade, Editora, Emprestimo, Genero, Livro, Usuario

admin.site.register(Cidade)
admin.site.register(Usuario)
admin.site.register(Editora)
admin.site.register(Autor)
admin.site.register(Livro)
admin.site.register(Emprestimo)
admin.site.register(Genero)
