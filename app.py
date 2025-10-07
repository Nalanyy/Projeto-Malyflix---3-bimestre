from flask import Flask, render_template
import os

from banco_dados.db_sqlite import db, init_db
from modelos.classes import *  # Agora usando o mesmo db corretamente

from blueprints.usuario.usuario_bp import usuario_bp
from blueprints.filme.filme_bp import filme_bp
from blueprints.favorito.favorito_bp import favorito_bp
from blueprints.avaliacao.avaliacao_bp import avaliacao_bp

app = Flask(__name__)

app.secret_key = "Malyflix" 
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///malyflix.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

UPLOAD_FOLDER = os.path.join(app.root_path, 'static', 'img')
os.makedirs(UPLOAD_FOLDER, exist_ok=True)
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER

init_db(app)

with app.app_context():
    db.create_all()

NOME_IMAGEM_PADRAO = "padrao.png"

def extensoes_permitidas(nome_arquivo):
    return '.' in nome_arquivo and nome_arquivo.rsplit('.', 1)[1].lower() in {'png', 'jpg', 'jpeg'}

# Blueprints
app.register_blueprint(usuario_bp, url_prefix='/usuario')
app.register_blueprint(filme_bp, url_prefix='/filme')
app.register_blueprint(favorito_bp, url_prefix='/favorito')
app.register_blueprint(avaliacao_bp, url_prefix='/avaliacao')

@app.route('/')
def home():
    return render_template('home.html')

if __name__ == '__main__':
    app.run(debug=True)
