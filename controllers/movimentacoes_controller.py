from flask import Blueprint, render_template, request

movimentacoes_bp = Blueprint('movimentacoes', __name__)

@movimentacoes_bp.route('/movimentacoes', methods=['GET', 'POST'])
def movimentacoes():
    registrada = False
    if request.method == 'POST':
        # Pronto para receber entrada/saída e gravar no MySQL depois
        registrada = True
    return render_template('movimentacoes.html', registrada=registrada)