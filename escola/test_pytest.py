import requests 

class TestCursos:
    
    headers_andre = { 'Authorization' : 'Token 82fca84e08b812dad5abedd56391b041ce745638'}
    headers_antonia = { 'Authorization' : 'Token 36aa830e5d9b73534ce692496d62c4995251d490'}

    url_base   = 'http://localhost:8000/api/v3/'
    url_cursos = f'{url_base}cursos/'
    url_avaliacoes = f'{url_base}avaliacoes/'

    def test_get_cursos(self):
        cursos = requests.get(url=self.url_cursos, headers=self.headers_antonia)

        assert cursos.status_code == 200 

    def test_get_curso(self):
        cursos = requests.get(url=f'{self.url_cursos}1/', headers=self.headers_antonia)

        assert cursos.status_code == 200  

    def test_post_curso(self):

        novo = {
            "titulo" : "Curso de Programacao com Rubi",
            "url" : "http://www.geekuniversityu.com.br/cpr"
        }

        resultado = requests.post(self.url_cursos, headers=self.headers_antonia, data=novo)

        assert resultado.status_code == 201
        assert resultado.json()['titulo'] == novo['titulo']
        assert resultado.json()['url'] == novo['url']

    def test_put_curso(self):

        update_curso = {
            "titulo" : "Curso de Programacao com Rubi 2",
            "url" : "http://www.geekuniversityu.com.br/cpr"
        }

        resultado = requests.put(f'{self.url_cursos}1/', headers=self.headers_antonia, data=update_curso) 
        
        assert resultado.status_code == 200 

    def test_put_titulo(self):
        update_curso = {
            "titulo" : "Curso de Programacao com Rubi 2",
            "url" : "http://www.geekuniversityu.com.br/cpr"
        }

        resultado = requests.put(f'{self.url_cursos}6/', headers=self.headers_antonia, data=update_curso) 
        
        assert resultado.status_code == 200 
        assert resultado.json()['titulo'] == update_curso['titulo']

    def test_put_url(self):
        update_curso = {
            "titulo" : "Curso de Programacao com Rubi 2",
            "url" : "http://www.geekuniversityu.com.br/cpr"
        }

        resultado = requests.put(f'{self.url_cursos}6/', headers=self.headers_antonia, data=update_curso) 
        
        assert resultado.status_code == 200 
        assert resultado.json()['url'] == update_curso['url']

    def test_delete_curso(self):

        resultado = requests.delete(f'{self.url_cursos}6/', headers=self.headers_antonia)

        assert resultado.status_code == 204 and len(resultado.text) == 0



