from banco_dados.db_sqlite import db
from modelos.classes import Avaliacao, Usuario

class AvaliacaoDAO:
    def criar(self, nota, comentario, id_usuario, id_filme):
        nova_avaliacao = Avaliacao(
            nota=nota,
            comentario=comentario,
            id_usuario=id_usuario,
            id_filme=id_filme
        )
        db.session.add(nova_avaliacao)
        db.session.commit()
        return nova_avaliacao

    def listar_todos(self):
        return Avaliacao.query.all()

    def buscar_por_id(self, id_avaliacao):
        return Avaliacao.query.get(id_avaliacao)

    def listar_avaliacoes_e_comentarios(self, id_filme):
        resultados = (
            db.session.query(Usuario.nome, Avaliacao.nota, Avaliacao.comentario)
            .join(Usuario, Avaliacao.id_usuario == Usuario.id)
            .filter(Avaliacao.id_filme == id_filme)
            .all()
        )
        return resultados

    def atualizar(self, id_avaliacao, nota=None, comentario=None):
        avaliacao = Avaliacao.query.get(id_avaliacao)
        if avaliacao:
            if nota is not None:
                avaliacao.nota = nota
            if comentario is not None:
                avaliacao.comentario = comentario
            db.session.commit()
        return avaliacao

    def deletar(self, id_avaliacao):
        avaliacao = Avaliacao.query.get(id_avaliacao)
        if avaliacao:
            db.session.delete(avaliacao)
            db.session.commit()
            return True
        return False
