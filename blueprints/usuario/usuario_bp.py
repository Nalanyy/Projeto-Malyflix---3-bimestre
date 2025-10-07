from flask import Blueprint, render_template, request, redirect, url_for, session
from dao.usuarioDAO import UsuarioDAO
from modelos.classes import Usuario

usuario_bp = Blueprint('usuario', __name__, template_folder='templates')

usuarioDAO = UsuarioDAO()

@usuario_bp.route('/login')
def login():
    return render_template('usuario/login.html')

@usuario_bp.route('/processar_login', methods=['POST'])
def processar_login():
    email = request.form.get('email')
    senha = request.form.get('senha')
    usuario = Usuario.query.filter_by(email=email, senha=senha).first()
    if usuario:
        session['id'] = usuario.id
        session['logado'] = True
        return redirect(url_for('filme.listar_filme'))
    return redirect(url_for('usuario.login'))

@usuario_bp.route('/form_cadastrar')
def form_cadastrar():
    return render_template('usuario/form_inserir.html')

@usuario_bp.route('/cadastrar', methods=['POST'])
def cadastrar():
    nome = request.form.get('nome')
    email = request.form.get('email')
    senha = request.form.get('senha')

    usuarioDAO.criar(nome=nome, email=email, senha=senha)
    return redirect(url_for('usuario.login'))

@usuario_bp.route('/sair')
def sair():
    session.pop('id', None)
    session.pop('logado', None)
    return redirect(url_for('home'))
