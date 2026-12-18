import requests

headers_andre = { 'Authorization' : 'Token 82fca84e08b812dad5abedd56391b041ce745638'}
headers_antonia = { 'Authorization' : 'Token 36aa830e5d9b73534ce692496d62c4995251d490'}

url_base   = 'http://localhost:8000/api/v3/'
url_cursos = url_base + 'cursos/'
url_avaliacoes = url_base + 'avaliacoes/'


curso_atualizacao = { 
                      "titulo" : "Novo Curso de Scrum 3", 
                      "url" : "http://www.geekuniversity.com.br/mcs3"
                    }

resultado = requests.put(url=f'{url_cursos}6/', headers=headers_andre, data=curso_atualizacao)

print(resultado.status_code)
assert resultado.status_code == 200

assert resultado.json()['titulo'] == curso_atualizacao['titulo']
assert resultado.json()['url'] == curso_atualizacao['url']

