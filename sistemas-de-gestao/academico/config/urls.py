"""
URL configuration for config project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from django.views.generic import TemplateView

from app.views import (
    AreaView,
    AvaliacaoView,
    CidadeView,
    CursoView,
    DisciplinaCursoView,
    DisciplinaView,
    FrequenciaView,
    InstituicaoView,
    MatriculaView,
    OcorrenciaView,
    OcupacaoView,
    PeriodoView,
    PessoaView,
    TipoAvaliacaoView,
    TurmaView,
)

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", TemplateView.as_view(template_name="index.html"), name="index"),
    path('pessoa/', PessoaView.as_view(), name='pessoa'),
    path('cidade/', CidadeView.as_view(), name='cidade'),
    path('area/', AreaView.as_view(), name='area'),
    path('turma/', TurmaView.as_view(), name='turma'),
    path('periodocurso/', PeriodoView.as_view(), name='periodo'),
    path('ocupacao/', OcupacaoView.as_view(), name='ocupacao'),
    path('tipoavaliacao/', TipoAvaliacaoView.as_view(), name='tipoavaliacao'),
    path('instituicao/', InstituicaoView.as_view(), name='instituicao'),
    path('curso/', CursoView.as_view(), name='curso'),
    path('disciplina/', DisciplinaView.as_view(), name='disciplina'),
    path('disciplinacurso/', DisciplinaCursoView.as_view(), name='disciplinacurso'),
    path('ocorrencia/', OcorrenciaView.as_view(), name='ocorrencia'),
    path('avaliacao/', AvaliacaoView.as_view(), name='avaliacao'),
    path('frequencia/', FrequenciaView.as_view(), name='frequencia'),
    path('matricula/', MatriculaView.as_view(), name='matricula'),
]

