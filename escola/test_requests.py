import requests 

# GET Avaliacoes 
avaliacoes = requests.get('http://127.0.0.1:8000/api/v3/avaliacoes/')
"""
print(avaliacoes.json())
print(type(avaliacoes.json()))
print(avaliacoes.json()['count'])
print(avaliacoes.json()['next'])
print(avaliacoes.json()['previous'])
print(avaliacoes.json()['results'])
print(type(avaliacoes.json()['results']))
# Acessando o primeiro elemento da lista de results

print(avaliacoes.json()['results'][0])
print(avaliacoes.json()['results'][0]['comentario'])

# Acessando o último elemento da lista 
print(avaliacoes.json()['results'][-1])
print(avaliacoes.json()['results'][-1]['comentario'])

# GET Avaliacao
avaliacao = requests.get('http://127.0.0.1:8000/api/v3/avaliacoes/2/')
print(avaliacao.json())

avaliacao = requests.get('http://127.0.0.1:8000/api/v3/avaliacoes/22/')
print(avaliacao.json())
"""
#GET Cursos

cursos = requests.get('http://127.0.0.1:8000/api/v3/cursos/')
print(cursos.json())