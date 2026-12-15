from django.db import models

# Create your models here.
class Index(models.Model):
    nome = models.CharField(max_length=100, verbose_name="Nome da cidade")
    uf = models.CharField(max_length=2, verbose_name="UF")
    def __str__(self):
        return f"{self.nome}"
    class Meta:
        verbose_name = "Cidade"
        verbose_name_plural = "Cidades"

class Cidade(models.Model):
    nome = models.CharField(max_length=100, verbose_name="Nome da cidade")
    uf = models.CharField(max_length=2, verbose_name="UF")
    def __str__(self):
        return f"{self.nome}"
    class Meta:
        verbose_name = "Cidade"
        verbose_name_plural = "Cidades"

class Area(models.Model):
    nome = models.CharField(max_length=100, verbose_name="Nome do Curso")
    def __str__(self):
        return f"{self.nome}"
    class Meta:
        verbose_name = "Area"
        verbose_name_plural = "Areas"

class Turma(models.Model):
    nome = models.CharField(max_length=100, verbose_name="Nome da Turma")
    turno = models.CharField(max_length=100, verbose_name="Turno(matutino, vespertino, noturno)")
    def __str__(self):
        return f"{self.nome}"
    class Meta:
        verbose_name = "Turma"
        verbose_name_plural = "Turmas"

class Periodocurso(models.Model):
    periodo = models.CharField(max_length=100, verbose_name=" 1º período, 2º período, etc")
    def __str__(self):
        return f"{self.periodo}"
    class Meta:
        verbose_name = "Periodo"
        verbose_name_plural = "Periodos"

class Ocupacao(models.Model):
    nome = models.CharField(max_length=100, verbose_name="Nome da ocupação(Professor, estudante, coordenador, diretor)")
    def __str__(self):
        return f"{self.nome}"
    class Meta:
        verbose_name = "Ocupacao"
        verbose_name_plural = "Ocupacaos"

class TipoAvaliacao(models.Model):
    tipo = models.CharField(max_length=100, verbose_name="Tipo(Prova, trabalho, projeto, lista de execício)")
    def __str__(self):
        return f"{self.tipo}"
    class Meta:
        verbose_name = "TipoAvaliacao"
        verbose_name_plural = "TipoAvaliacaos"

class Instituicao(models.Model):
    nome = models.CharField(max_length=100, verbose_name="Nome da Instituicao")
    site = models.CharField(max_length=100, verbose_name="Site da Instituicao")
    telefone = models.CharField(max_length=20, verbose_name="Telefone da Instituicao")
    cidade = models.ForeignKey(Cidade, on_delete=models.CASCADE)
    def __str__(self):
        return f"{self.nome}"
    class Meta:
        verbose_name = "Instituicao"
        verbose_name_plural = "Intituicaos"

class Pessoa(models.Model):
    nome = models.CharField(max_length=100, verbose_name="Nome")
    nomepai = models.CharField(max_length=100, verbose_name="Nome do Pai")
    nomemae = models.CharField(max_length=100, verbose_name="Nome da Mae")
    datanasc = models.DateField()
    cpf = models.CharField(max_length=15, verbose_name="CPF")
    email = models.CharField(max_length=20, verbose_name="Email")
    cidade = models.ForeignKey(Cidade, on_delete=models.CASCADE)
    ocupacao = models.ForeignKey(Ocupacao, on_delete=models.CASCADE)
    def __str__(self):
        return f"{self.nome}"
    class Meta:
        verbose_name = "Pessoa"
        verbose_name_plural = "Pessoas"

class Curso(models.Model):
    nome = models.CharField(max_length=100, verbose_name="Nome")
    cargahoraria = models.CharField(max_length=100, verbose_name="Carga Horaria Total")
    duracao = models.CharField(max_length=100, verbose_name="Meses de duracao")
    area = models.ForeignKey(Area, on_delete=models.CASCADE)
    instituicao = models.ForeignKey(Instituicao, on_delete=models.CASCADE)
    def __str__(self):
        return f"{self.nome}"
    class Meta:
        verbose_name = "Curso"
        verbose_name_plural = "Cursos"

class Disciplina(models.Model):
    nome = models.CharField(max_length=100, verbose_name="Nome da disciplina:")
    area = models.ForeignKey(Area, on_delete=models.CASCADE)
    def __str__(self):
        return f"{self.nome}"
    class Meta:
        verbose_name = "Disciplina"
        verbose_name_plural = "Disciplina"

class DisciplinaCurso(models.Model):
    nome = models.ForeignKey(Disciplina, on_delete=models.CASCADE)
    cargahoaria = models.CharField(max_length=100, verbose_name="Carga Horaria da disciplina:")
    curso = models.ForeignKey(Curso, on_delete=models.CASCADE)
    periodo = models.ForeignKey(Periodocurso, on_delete=models.CASCADE)
    def __str__(self):
        return f"{self.nome}"
    class Meta:
        verbose_name = "DisciplinaCurso"
        verbose_name_plural = "DisciplinaCurso"

class Ocorrencia(models.Model):
    descricao = models.CharField(max_length=100, verbose_name="Descricao da ocorrencia:")
    data = models.DateField()
    curso = models.ForeignKey(Curso, on_delete=models.CASCADE)
    disciplina = models.ForeignKey(Disciplina, on_delete=models.CASCADE)
    pessoa = models.ForeignKey(Pessoa, on_delete=models.CASCADE)
    def __str__(self):
        return f"{self.descricao, self.data}"
    class Meta:
        verbose_name = "Ocorrencia"
        verbose_name_plural = "Ocorrencias"

class Avaliacao(models.Model):
    descricao = models.CharField(max_length=100, verbose_name="Descricao da Avalaicao:")
    curso = models.ForeignKey(Curso, on_delete=models.CASCADE)
    disciplina = models.ForeignKey(Disciplina, on_delete=models.CASCADE)
    def __str__(self):
        return f"{self.descricao}"
    class Meta:
        verbose_name = "Avaliacao"
        verbose_name_plural = "Avaliacoes"

class Frequencia(models.Model):
    curso = models.ForeignKey(Curso, on_delete=models.CASCADE)
    disciplina = models.ForeignKey(Disciplina, on_delete=models.CASCADE)
    pessoa = models.ForeignKey(Pessoa, on_delete=models.CASCADE)
    numerofalta = models.CharField(max_length=100, verbose_name="Numero de Faltas:")
    def __str__(self):
        return f"{self.numerofalta}"
    class Meta:
        verbose_name = "Frequencia"
        verbose_name_plural = "Frequencias"

class Matricula(models.Model):
    instituicao = models.ForeignKey(Instituicao, on_delete=models.CASCADE)
    curso = models.ForeignKey(Curso, on_delete=models.CASCADE)
    pessoa = models.ForeignKey(Pessoa, on_delete=models.CASCADE)
    datainicio = models.DateField()
    datatermino = models.DateField()
    def __str__(self):
        return f"{self.datainicio, self.datatermino}"
    class Meta:
        verbose_name = "Matricula"
        verbose_name_plural = "Matriculas"

