import requests

headers_andre = { 'Authorization' : 'Token 82fca84e08b812dad5abedd56391b041ce745638'}
headers_antonia = { 'Authorization' : 'Token 36aa830e5d9b73534ce692496d62c4995251d490'}

url_base   = 'http://localhost:8000/api/v3/'
url_cursos = url_base + 'cursos/'
url_avaliacoes = url_base + 'avaliacoes/'

novo_curso = {
    "titulo" : "Gerencia Ágil de Projetos com Scrum",
    "url" : "http://www.geekuniversity.com.br/scrum"
}

resultado = requests.post( url=url_cursos, headers=headers_antonia, data=novo_curso)

# Testando o codigo do status Http

assert resultado.status_code == 201 

# Testando se o titulo do curso retornado é o mesmo do informado 

assert resultado.json()['titulo'] == novo_curso['titulo']

