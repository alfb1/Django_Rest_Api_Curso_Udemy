from django.urls import path, include 
from .API.views1 import CursoAPIView, AvaliacaoAPIView 

#from rest_framework import routers

#router = routers.DefaultRouter()
#router.register(r'cursos', CursoAPIView, basename="cursos")
#router.register(r'avaliacoes', AvaliacaoAPIView, basename="avaliacoes")

urlpatterns = [
    #path('', include(router.urls)),
    path('cursos/', CursoAPIView.as_view(), name="cursos"),
    path("avaliacoes/", AvaliacaoAPIView.as_view(), name="avaliacoes")
]