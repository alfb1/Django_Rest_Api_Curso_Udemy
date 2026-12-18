from cursos.models import Curso, Avaliacao 
from .serializers import CursoSerializer, AvaliacaoSerializer
from rest_framework import viewsets, status
from rest_framework.response import Response
from rest_framework.views import APIView

class CursoAPIView(APIView):
    """
    API de Cursos
    """
    #queryset = Curso.objects.all()
    #serializer_class = CursoSerializer
    
    def get(self, request):
        cursos = Curso.objects.all() 
        serializer = CursoSerializer( cursos, many=True )
        return Response(serializer.data)

    def post(self, request):
        serializer = CursoSerializer(data = request.data)
        if serializer.is_valid(raise_exception=True):
            serializer.save()
            #return Response( serializer.data, status=status.HTTP_201_CREATED)
            serializer_response = {"id":serializer.data['id'], "curso": serializer.data['titulo']}
            return Response( serializer_response, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        

class AvaliacaoAPIView(APIView):
    """
    API de Avaliacao
    """

    #queryset = Avaliacao.objects.all()
    #serializer_class = AvaliacaoSerializer

    def get(self, request):
        avaliacoes = Avaliacao.objects.all() 
        serializer = AvaliacaoSerializer(avaliacoes, many=True)
        return Response(serializer.data)

    def post(self, request):
        serializer = AvaliacaoSerializer(data=request.data)
        if serializer.is_valid(raise_exception=True):
          serializer.save()
          return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
