from django.contrib import admin

# Register your models here.
from .models import Curso, Avaliacao

admin.site.register(Curso)
#class CursoAdmin( admin.ModelAdmin ):
#    list_display = ('titulo', 'url', 'criacao', 'atualizacao', 'ativo')

admin.site.register(Avaliacao)
#class AvaliacaoAdmin( admin.ModelAdmin ):
#    list_display = ('curso', 'nome', 'email', 'nota', 'criacao', 'atualizacao', 'ativo')