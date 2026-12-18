from rest_framework import viewsets
from rest_framework.decorators import action
from rest_framework.response import Response
from cursos.models import Curso, Avaliacao 
from .serializers import CursoSerializer, AvaliacaoSerializer

from cursos.API.permissions import EhSuperUser # aula 27 

from rest_framework import mixins, permissions
"""
API V3
"""
class CursoViewSet( viewsets.ModelViewSet):

    queryset = Curso.objects.all() 
    serializer_class = CursoSerializer 

    permission_classes = ( EhSuperUser, permissions.DjangoModelPermissions, ) # aula 27 


    @action(methods=['get'], detail=True)
    def avaliacoes(self, request, pk=None):

        # pagination - cap. 23
        # test url
        # http://127.0.0.1:8000/api/v3/cursos/8/avaliacoes/
        self.pagination_class.page_size = 1 
        avaliacoes = Avaliacao.objects.filter(curso_id=pk)
        page = self.paginate_queryset(avaliacoes)
        print("page :")
        print(page)
        if page is not None:
            serializer = AvaliacaoSerializer(page, many=True)
            return self.get_paginated_response(serializer.data)
            
        #end pagination 
        # nao mais necessario devido a paginacao acima
        # curso = self.get_object() 
        # model Avaliacao - field curso -  related_name='avaliacoes'
        # serializer = AvaliacaoSerializer(curso.avaliacoes.all(), many=True)
        # apoós pagination :

        serializer = AvaliacaoSerializer(avaliacoes, many=True)
        return Response(serializer.data)

    

class AvaliacaoViewSet( viewsets.ModelViewSet ):

    queryset = Avaliacao.objects.all() 
    serializer_class = AvaliacaoSerializer
"""
# Aula 21 - Custmizando ViewSets :

class AvaliacaoViewSet(
    mixins.ListModelMixin,
    #mixins.CreateModelMixin,
    mixins.RetrieveModelMixin,
    #mixins.UpdateModelMixin,
    #mixins.DestroyModelMixin,
    viewsets.GenericViewSet
):
    queryset = Avaliacao.objects.all() 
    serializer_class = AvaliacaoSerializer

"""