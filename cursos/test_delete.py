import requests 

headers_andre = { 'Authorization' : 'Token 82fca84e08b812dad5abedd56391b041ce745638'}
headers_antonia = { 'Authorization' : 'Token 36aa830e5d9b73534ce692496d62c4995251d490'}

url_base   = 'http://localhost:8000/api/v3/'
url_cursos = url_base + 'cursos/'
url_avaliacoes = url_base + 'avaliacoes/'

resultado = requests.delete(url=f'{url_cursos}6/', headers=headers_andre)
print( resultado.status_code )
print( resultado.text )
# Testando o retorno da acao
assert resultado.status_code == 204

# Testando se retornou algo
assert len(resultado.text) == 0