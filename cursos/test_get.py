import requests 

headers_andre = { 'Authorization' : 'Token 82fca84e08b812dad5abedd56391b041ce745638'}
headers_antonia = { 'Authorization' : 'Token 36aa830e5d9b73534ce692496d62c4995251d490'}

url_base   = 'http://localhost:8000/api/v3/'
url_cursos = url_base + 'cursos/'
url_avaliacoes = url_base + 'avaliacoes/'

resultado_cursos = requests.get(url=url_cursos, headers=headers_antonia)

print("cursos\n")
# print(resultado_cursos.json())

# Testando se o endpoint está correto
assert resultado_cursos.status_code == 200 

# Testando a quantidade de registros 
assert resultado_cursos.json()['count'] == 6

# Testando o nome do primeiro comentario
assert resultado_cursos.json()['results'][0]['titulo'] == 'Programação em Python do básico ao avançado'


