import requests 
import jsonpath 

avaliacoes = requests.get('http://localhost:8000/api/v3/avaliacoes')
resultados = jsonpath.jsonpath(avaliacoes.json(), 'results')
print("resultado\n")
print(resultados)

primeiro_elemento = jsonpath.jsonpath(avaliacoes.json(), 'results[0]')
print("primeiro elemento\n")
print(primeiro_elemento)

ultimo_elemento = jsonpath.jsonpath(avaliacoes.json(), 'results[:]')
nome = jsonpath.jsonpath(avaliacoes.json(), 'results[:].email')

print("ultimo elemento\n")
print(ultimo_elemento)

print("nome\n")
print(nome)

# Todos os nomes das pessoas que avaliaram o curso
nomes = jsonpath.jsonpath(avaliacoes.json(),"results[*].nome")
print(nomes)