from flask import Blueprint, request, redirect, url_for, session, render_template
from dao.avaliacaoDAO import AvaliacaoDAO
from modelos.classes import Avaliacao

avaliacao_bp = Blueprint('avaliacao', __name__, template_folder='templates')

avaliacaoDAO = AvaliacaoDAO()

@avaliacao_bp.route('/avaliar_comentar/<int:id_filme>', methods=['GET'])
def form_avaliar_comentar(id_filme):
    if not session.get('logado'):
        return redirect(url_for('usuario.login'))
    return render_template('avaliacao/form_avaliar_comentar.html', id_filme=id_filme)

@avaliacao_bp.route('/adicionar_avaliacao', methods=['POST'])
def adicionar_avaliacao():
    if not session.get('logado'):
        return redirect(url_for('usuario.login'))

    try:
        id_filme = int(request.form.get('id_filme'))
        nota = float(request.form.get('nota'))
        comentario = request.form.get('comentario')
    except (TypeError, ValueError):
        return "Dados inválidos", 400

    if not comentario:
        return "Comentário obrigatório", 400

    avaliacaoDAO.criar(nota=nota, comentario=comentario, id_usuario=session['id'], id_filme=id_filme)
    return redirect(url_for('filme.listar_filme'))

@avaliacao_bp.route('/detalhes/<int:id_filme>')
def detalhes_avaliacoes(id_filme):
    if not session.get('logado'):
        return redirect(url_for('usuario.login'))

    avaliacoes = Avaliacao.query.filter_by(id_filme=id_filme).all()

    avaliacoes_formatadas = [
        {
            "usuario_nome": a.usuario.nome if a.usuario else "Desconhecido",
            "nota": a.nota,
            "comentario": a.comentario
        } for a in avaliacoes
    ]

    return render_template(
        'avaliacao/detalhes.html',
        avaliacoes=avaliacoes_formatadas,
        id_filme=id_filme
    )
