from banco_dados.db_sqlite import db
from modelos.classes import Usuario

class UsuarioDAO:
    def criar(self, nome, email, senha):
        novo_usuario = Usuario(nome=nome, email=email, senha=senha)
        db.session.add(novo_usuario)
        db.session.commit()
        return novo_usuario

    def listar_todos(self):
        return Usuario.query.all()

    def buscar_por_id(self, id_usuario):
        return Usuario.query.get(id_usuario)

    def atualizar(self, id_usuario, nome=None, email=None, senha=None):
        usuario = Usuario.query.get(id_usuario)
        if usuario:
            if nome:
                usuario.nome = nome
            if email:
                usuario.email = email
            if senha:
                usuario.senha = senha
            db.session.commit()
        return usuario

    def deletar(self, id_usuario):
        usuario = Usuario.query.get(id_usuario)
        if usuario:
            db.session.delete(usuario)
            db.session.commit()
            return True
        return False
