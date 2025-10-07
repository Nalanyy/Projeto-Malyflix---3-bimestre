from banco_dados.db_sqlite import db  # ✅ Usa a instância certa

class Usuario(db.Model):
    __tablename__ = 'usuario'

    id = db.Column(db.Integer, primary_key=True)
    nome = db.Column(db.String(50))
    email = db.Column(db.String(100), unique=True, nullable=False)
    senha = db.Column(db.String(100), nullable=False)

    avaliacoes = db.relationship('Avaliacao', back_populates='usuario', cascade="all, delete-orphan")
    favoritos = db.relationship('Favorito', back_populates='usuario', cascade="all, delete-orphan")
    filmes = db.relationship('Filme', back_populates='usuario', cascade="all, delete-orphan")


class Filme(db.Model):
    __tablename__ = 'filme'

    id = db.Column(db.Integer, primary_key=True)
    nome = db.Column(db.String(50))
    genero = db.Column(db.String(50))
    imagem_url = db.Column(db.String(200))
    id_usuario = db.Column(db.Integer, db.ForeignKey('usuario.id'))

    usuario = db.relationship('Usuario', back_populates='filmes')
    avaliacoes = db.relationship('Avaliacao', back_populates='filme', cascade="all, delete-orphan")
    favoritos = db.relationship('Favorito', back_populates='filme', cascade="all, delete-orphan")


class Avaliacao(db.Model):
    __tablename__ = 'avaliacao'

    id = db.Column(db.Integer, primary_key=True)
    nota = db.Column(db.Float)
    comentario = db.Column(db.String(200))
    id_usuario = db.Column(db.Integer, db.ForeignKey('usuario.id'))
    id_filme = db.Column(db.Integer, db.ForeignKey('filme.id'))

    usuario = db.relationship('Usuario', back_populates='avaliacoes')
    filme = db.relationship('Filme', back_populates='avaliacoes')


class Favorito(db.Model):
    __tablename__ = 'favorito'

    id = db.Column(db.Integer, primary_key=True)
    id_usuario = db.Column(db.Integer, db.ForeignKey('usuario.id'))
    id_filme = db.Column(db.Integer, db.ForeignKey('filme.id'))

    usuario = db.relationship('Usuario', back_populates='favoritos')
    filme = db.relationship('Filme', back_populates='favoritos')
