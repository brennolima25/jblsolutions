from flask import Flask
from controllers.home_controller import home_bp
from controllers.dashboard_controller import dashboard_bp
from controllers.produtos_controller import produtos_bp
from controllers.novo_produto_controller import novo_produto_bp
from controllers.movimentacoes_controller import movimentacoes_bp
from controllers.fornecedores_controller import fornecedores_bp

app = Flask(__name__)

# Registrando os controllers (Blueprints)
app.register_blueprint(home_bp)
app.register_blueprint(dashboard_bp)
app.register_blueprint(produtos_bp)
app.register_blueprint(novo_produto_bp)
app.register_blueprint(movimentacoes_bp)
app.register_blueprint(fornecedores_bp)

if __name__ == '__main__':
    app.run(debug=True, port=5000, host='0.0.0.0')