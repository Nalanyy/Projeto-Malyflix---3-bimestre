from banco_dados.db_sqlite import db
from modelos.classes import Favorito, Filme, Usuario
from flask import  request, redirect, url_for, session

class FavoritoDAO:
    def criar(self, id_usuario, id_filme):
        existente = Favorito.query.filter_by(id_usuario=id_usuario, id_filme=id_filme).first()
        if existente:
            return "Filme já está nos favoritos!"
        
        novo_favorito = Favorito(id_usuario=id_usuario, id_filme=id_filme)
        db.session.add(novo_favorito)
        db.session.commit()
        return novo_favorito

    def listar_todos(self):
        return Favorito.query.all()

    def buscar_por_id(self, id_favorito):
        return Favorito.query.get(id_favorito)

    def listar_por_usuario(self, id_usuario):
        resultados = (
            db.session.query(
                Filme.id.label("filme_id"),
                Filme.nome.label("filme_nome"),
                Filme.genero.label("filme_genero"),
                Filme.imagem_url.label("filme_imagem_url"),
                Usuario.nome.label("usuario_nome")
            )
            .join(Favorito, Favorito.id_filme == Filme.id)
            .join(Usuario, Favorito.id_usuario == Usuario.id)
            .filter(Favorito.id_usuario == id_usuario)
            .all()
        )
        return resultados



    def deletar(self, id_favorito):
        id_filme = request.form.get('id_filme')
        id_favorito = Favorito.query.filter_by(id_usuario=session['id'], id_filme=id_filme).first()
        if id_favorito:
            db.session.delete(id_favorito)
            db.session.commit()
        return redirect(url_for('favorito.listar_favoritos'))
    
    def deletar_por_usuario_filme(self, id_usuario, id_filme):
        favorito = Favorito.query.filter_by(id_usuario=id_usuario, id_filme=id_filme).first()
        if favorito:
            db.session.delete(favorito)
            db.session.commit()
            return True
        return False
