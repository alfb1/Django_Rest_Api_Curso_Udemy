Instal Django Rest Framework, mardown and django-filter :

pip install djangorestframework markdown django-filter

Requirements :

pip freeze > Requirements.txt

site :

https://www.django-rest-framework.org/

settings.py 


INSTALLED_APPS = [
...,
'django_filters',
'rest_framework',
]

# DRF 
REST_FRAMEWORK = {
    'DEFAULT_AUTHENTICATION_CLASSES' : (
        'rest_framework.authentication.SessionAuthentication'
    ),
    'DEFAULT_PERMISSION_CLASSES' : (
        'rest_framework.permissions.IsAuthenticatedOrReadOnly',
    )
}

Insomnia.rest : 
https://insomnia.rest/


SERIALIZERS
Seção 3 

13 - Usando O Model Serializers 

Shell

python manage.py Shell

>>> from rest_framework.renderers import JSONRenderer
>>> from cursos.models import Curso
>>> from cursos.API.serializers import CursoSerializer

>>> curso = Curso.objects.latest('id')
>>> curso
<Curso: Crie APIs REST com Python e Django REST Framework: Essencial>
>>> curso.titulo
'Crie APIs REST com Python e Django REST Framework: Essencial'

>>> serializer = CursoSerializer(curso)
>>> serializer
CursoSerializer(<Curso: Crie APIs REST com Python e Django REST Framework: Essencial>):
    id = BigIntegerField(label='ID', read_only=True)
    titulo = CharField(max_length=255)
    url = URLField(max_length=200, validators=[<UniqueValidator(queryset=Curso.objects.all())>])
    criacao = DateTimeField(read_only=True)
    ativo = BooleanField(required=False)
>>> type(serializer)
<class 'cursos.API.serializers.CursoSerializer'>
>>> serializer.data
{'id': 4, 'titulo': 'Crie APIs REST com Python e Django REST Framework: Essencial', 'url': 'https://www.udemy.com/course/criando-apis-rest-com-django-rest-framework-essencial/?couponCode=CP261202G1', 'criacao': '2026-12-02T10:31:48.307383Z', 'ativo': True}
>>> JSONRenderer().render(serializer.data)
b'{"id":4,"titulo":"Crie APIs REST com Python e Django REST Framework: Essencial","url":"https://www.udemy.com/course/criando-apis-rest-com-django-rest-framework-essencial/?couponCode=CP261202G1","criacao":"2026-12-02T10:31:48.307383Z","ativo":true}'

>>> type(serializer.data)
>>> type(JSONRenderer().render(serializer.data))


obs 
criar a opcao para trazer todas as avaliacoes de um curso especifico
criar a opcao para trazer todos as avaliacoes em todos os cursos 

Aula 30 - Recapitular os campos calculados em django_rest 

obs
Verificar a aula de authentication para continuar a aula 33 - Utilizando Requests

Aula 33
Instalado Requests
pip install requests 

Aula 34 JsonPath
pip install jsonpath

Aula 39 PyTest 

pip install pytest