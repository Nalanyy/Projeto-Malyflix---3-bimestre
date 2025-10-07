import os, time
from flask import Blueprint, render_template, request, redirect, url_for, session, current_app
from dao.filmeDAO import FilmeDAO
from dao.avaliacaoDAO import AvaliacaoDAO
from modelos.classes import Filme, db, Avaliacao

filme_bp = Blueprint('filme', __name__, template_folder='templates')

filmeDAO = FilmeDAO()
avaliacaoDAO = AvaliacaoDAO()

@filme_bp.route('/form_cadastrar_filme')
def form_cadastrar_filme():
    if not session.get('logado'):
        return redirect(url_for('usuario.login'))
    return render_template('filme/form_inserir.html')

@filme_bp.route('/cadastrar', methods=['POST'])
def cadastrar():
    if not session.get('logado'):
        return redirect(url_for('usuario.login'))

    nome = request.form.get('nome')
    genero = request.form.get('genero')
    imagem = request.files.get('imagem_url')

    if not nome or not genero or not imagem:
        return "Por favor, preencha todos os campos e envie uma imagem", 400

    filename = imagem.filename
    nome_base, extensao = os.path.splitext(filename)
    novo_nome = f"{nome_base}_{int(time.time())}{extensao}"
    caminho = os.path.join(current_app.root_path, 'static', 'img', novo_nome)
    imagem.save(caminho)
    imagem_url = f'/static/img/{novo_nome}'

    id_usuario = session.get('id')

    filmeDAO.criar(nome=nome, genero=genero, imagem_url=imagem_url, id_usuario=id_usuario)

    return redirect(url_for('filme.listar_filme'))

@filme_bp.route('/listar_filme')
def listar_filme():
    if not session.get('logado'):
        return redirect(url_for('usuario.login'))

    filmes = Filme.query.filter_by(id_usuario=session['id']).all()
    comentarios_por_filme = {}
    for filme in filmes:
        comentarios_por_filme[filme.id] = Avaliacao.query.filter_by(id_filme=filme.id).all()
    return render_template('filme/listar_filme.html', lista_filmes=filmes, comentarios=comentarios_por_filme)
