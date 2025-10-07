from flask import Blueprint, render_template, request, redirect, url_for, session
from dao.favoritoDAO import FavoritoDAO
from modelos.classes import Favorito, Filme, db

favorito_bp = Blueprint('favorito', __name__, template_folder='templates')

favoritoDAO = FavoritoDAO()

@favorito_bp.route('/adicionar', methods=['POST'])
def adicionar_aos_favoritos():
    if not session.get('logado'):
        return redirect(url_for('usuario.login'))

    id_usuario = session['id']
    id_filme = int(request.form.get('id_filme'))

    favoritoDAO.criar(id_usuario=id_usuario, id_filme=id_filme)
    return redirect(url_for('filme.listar_filme'))

@favorito_bp.route('/listar_favoritos')
def listar_favoritos():
    if not session.get('logado'):
        return redirect(url_for('usuario.login'))

    id_usuario = session['id']
    lista_favoritos = favoritoDAO.listar_por_usuario(id_usuario)
    return render_template('favorito/listar_favoritos.html', lista_favoritos=lista_favoritos)

@favorito_bp.route('/remover', methods=['POST'])
def remover_dos_favoritos():
    if not session.get('logado'):
        return redirect(url_for('usuario.login'))

    id_usuario = session['id']
    id_filme = int(request.form.get('id_filme'))

    favoritoDAO.deletar_por_usuario_filme(id_usuario, id_filme)
    return redirect(url_for('favorito.listar_favoritos'))
