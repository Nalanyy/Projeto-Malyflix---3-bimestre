from banco_dados.db_sqlite import db
from modelos.classes import Filme

class FilmeDAO:
    def criar(self, nome, genero, imagem_url,id_usuario):
        novo = Filme(nome=nome, genero=genero, imagem_url=imagem_url, id_usuario=id_usuario)
        db.session.add(novo)
        db.session.commit()
        return novo

    def listar_todos(self):
        return Filme.query.all()

    def buscar_por_id(self, id_filme):
        return Filme.query.get(id_filme)

    def atualizar(self, id_filme, nome=None, genero=None, imagem_url=None):
        filme = Filme.query.get(id_filme)
        if filme:
            if nome:
                filme.nome = nome
            if genero:
                filme.genero = genero
            if imagem_url:
                filme.imagem_url = imagem_url
            db.session.commit()
        return filme

    def deletar(self, id_filme):
        filme = Filme.query.get(id_filme)
        if filme:
            db.session.delete(filme)
            db.session.commit()
            return True
        return False
