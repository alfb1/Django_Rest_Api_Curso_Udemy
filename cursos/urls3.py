from .API.views3 import CursoViewSet, AvaliacaoViewSet
from rest_framework.routers import SimpleRouter 

router = SimpleRouter()

router.register('cursos', CursoViewSet)
router.register('avaliacoes', AvaliacaoViewSet)

