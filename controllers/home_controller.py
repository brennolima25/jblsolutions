from flask import Blueprint, render_template
from cnn import ConexaoBD

home_bp = Blueprint('home', __name__)

@home_bp.route('/')
def index():
    # Testando a conexão com o banco de dados
    db = ConexaoBD()
    conexao = db.conectar()
    
    if conexao:
        status_db = "Conectado ao MySQL com sucesso!"
        conexao.close()
    else:
        status_db = "Erro ao conectar ao banco de dados."

    return render_template('index.html', status_db=status_db)