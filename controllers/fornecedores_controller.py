from flask import Blueprint, render_template, request

fornecedores_bp = Blueprint('fornecedores', __name__)

@fornecedores_bp.route('/fornecedores', methods=['GET', 'POST'])
def fornecedores():
    cadastrado = False
    if request.method == 'POST':
        # Pronto para receber os dados do fornecedor e gravar no MySQL depois
        cadastrado = True
    return render_template('fornecedores.html', cadastrado=cadastrado)